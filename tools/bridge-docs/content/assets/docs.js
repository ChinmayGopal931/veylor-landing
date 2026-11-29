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

const guide = document.querySelector('article a[href="https://docs.veylor.cash/llm.txt"]');
if (guide && navigator.clipboard) {
  const button = document.createElement('button');
  button.className = 'copy-handbook';
  button.type = 'button';
  button.textContent = 'Copy guide';
  button.setAttribute('aria-live', 'polite');
  let reset;
  button.addEventListener('click', async () => {
    clearTimeout(reset);
    const response = fetch(guide.href).then(result => {
      if (!result.ok) throw new Error('Guide unavailable');
      return result.blob();
    });
    try {
      if (typeof ClipboardItem === 'function') {
        await navigator.clipboard.write([new ClipboardItem({
          'text/plain': response.then(blob => new Blob([blob], { type: 'text/plain' }))
        })]);
      } else {
        await navigator.clipboard.writeText(await (await response).text());
      }
      button.textContent = 'Copied';
    } catch {
      button.textContent = 'Open llm.txt to copy';
    }
    reset = setTimeout(() => { button.textContent = 'Copy guide'; }, 2500);
  });
  guide.after(button);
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
