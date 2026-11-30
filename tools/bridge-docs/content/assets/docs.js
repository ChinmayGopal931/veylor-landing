// These bookmarks predate the separate quickstart and API pages.
if (document.querySelector('[data-home]') && location.hash) {
  const destinations = {
    '#use-the-wallet': 'wallet/',
    '#try-the-bridge-on-testnet': 'quickstart/',
    '#understand-a-swap-before-building': 'protocol/',
    '#connect-to-testnet': 'quickstart/',
    '#preview-a-quote': 'quickstart/',
    '#fund-a-test-wallet': 'quickstart/',
    '#run-a-shielded-swap': 'quickstart/',
    '#forward-api-reference': 'api/',
    '#build-a-wallet-integration': 'api/'
  };
  const target = destinations[location.hash];
  if (target) {
    const oldIntro = ['#use-the-wallet', '#try-the-bridge-on-testnet', '#understand-a-swap-before-building'];
    location.replace(target + location.search + (oldIntro.includes(location.hash) ? '' : location.hash));
  }
}

function copySelection(text, focusAfter) {
  const field = document.createElement('textarea');
  field.className = 'docs-copy-selection';
  field.readOnly = true;
  field.value = text;
  document.body.append(field);
  field.focus({ preventScroll: true });
  field.select();
  try {
    return document.execCommand('copy');
  } finally {
    field.remove();
    focusAfter.focus({ preventScroll: true });
  }
}

function addCopyButton(link, label, keepLink = false) {
  const button = document.createElement('button');
  const status = document.createElement('span');
  button.type = 'button';
  button.className = 'docs-copy';
  button.textContent = label;
  status.className = 'docs-copy-status';
  status.setAttribute('role', 'status');
  link.after(button, status);
  link.hidden = !keepLink;
  let reset;
  button.addEventListener('click', async () => {
    if (button.hasAttribute('aria-busy')) return;
    clearTimeout(reset);
    button.setAttribute('aria-busy', 'true');
    status.textContent = '';
    const markdown = fetch(link.href).then(response => {
      if (!response.ok) throw new Error('Markdown unavailable');
      return response.text();
    });
    try {
      // Start the clipboard operation on the click, before fetching, for Safari.
      try {
        if (navigator.clipboard?.write && typeof ClipboardItem === 'function') {
          const plainText = markdown.then(text => new Blob([text], { type: 'text/plain' }));
          await navigator.clipboard.write([new ClipboardItem({ 'text/plain': plainText })]);
        } else {
          await navigator.clipboard.writeText(await markdown);
        }
      } catch {
        if (!copySelection(await markdown, button)) throw new Error('Copy unavailable');
      }
      button.textContent = 'Copied';
      status.textContent = label === 'Copy page' ? 'Page Markdown copied.' : 'Guide copied.';
      reset = setTimeout(() => { button.textContent = label; }, 2400);
    } catch {
      link.hidden = false;
      button.hidden = true;
      status.textContent = 'Open the Markdown link to copy the text.';
      link.focus();
    } finally {
      button.removeAttribute('aria-busy');
    }
  });
}

const markdownLink = document.querySelector('[data-page-markdown]');
if (markdownLink) addCopyButton(markdownLink, 'Copy page');

const guide = document.querySelector('article a[href="https://docs.veylor.cash/llm.txt"]');
if (guide) {
  guide.href = document.querySelector('link[rel="alternate"][type="text/plain"]').href;
  addCopyButton(guide, 'Copy guide', true);
}

for (const title of document.querySelectorAll('.md-sidebar--primary .md-nav__link > .md-ellipsis')) {
  const endpoint = /^(GET|POST)\s+(.+)$/.exec(title.textContent.trim());
  if (!endpoint) continue;
  const badge = document.createElement('span');
  badge.className = 'docs-method';
  badge.dataset.method = endpoint[1];
  badge.textContent = endpoint[1];
  const name = document.createElement('span');
  name.textContent = endpoint[2];
  title.classList.add('docs-endpoint');
  title.replaceChildren(badge, ' ', name);
}

const walkthrough = document.querySelector('article a[href="https://veylor.cash/how-it-works/#how"]');
if (walkthrough) {
  const frame = document.createElement('iframe');
  frame.className = 'swap-walkthrough';
  frame.title = 'Forward swap diagram with settlement and refund scenarios';
  frame.loading = 'lazy';
  frame.src = 'https://veylor.cash/how-it-works/?view=swap';
  window.addEventListener('message', event => {
    if (event.origin !== 'https://veylor.cash' || event.source !== frame.contentWindow) return;
    const message = event.data;
    if (message?.type === 'veylor-swap-height' && Number.isFinite(message.height)) {
      frame.style.height = Math.max(200, Math.min(1600, message.height)) + 'px';
    }
  });
  walkthrough.closest('p').before(frame);
}

// Open the route when a link points to a step in a hidden tab.
function showLinkedSwap() {
  const step = document.getElementById(location.hash.slice(1));
  const panel = step?.closest('.tabbed-block');
  if (!panel || panel.getClientRects().length) return;
  const panels = panel.parentElement;
  const index = Array.from(panels.children).indexOf(panel);
  const tab = panels.parentElement.querySelectorAll(':scope > input[type="radio"]')[index];
  if (tab) {
    tab.click();
    step.scrollIntoView();
  }
}
window.addEventListener('hashchange', showLinkedSwap);
showLinkedSwap();

// Keep the native route labels and links accessible when showing the wallet artwork.
for (const label of document.querySelectorAll('#choose-a-swap + .tabbed-set .tabbed-labels label')) {
  const assets = label.textContent.trim().split(' → ');
  if (assets.length !== 2 || assets.some(asset => !['ZEC', 'USDC', '0zkUSDC'].includes(asset))) continue;
  const icons = document.createElement('span');
  icons.className = 'swap-route-icons';
  icons.setAttribute('aria-hidden', 'true');
  for (const asset of assets) {
    if (icons.childElementCount) icons.append('→');
    const icon = document.createElement('span');
    icon.className = 'docs-icon icon-' + asset.toLowerCase();
    icons.append(icon);
  }
  (label.querySelector('a') || label).prepend(icons);
}
