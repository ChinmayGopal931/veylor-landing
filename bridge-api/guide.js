// Preserve section links shared before the introduction, quickstart and API became separate pages.
if (document.body.hasAttribute('data-bridge-home') && location.hash) {
  const section = location.hash.slice(1);
  const quickstart = ['connect-to-testnet', 'preview-a-quote', 'fund-a-test-wallet', 'run-a-shielded-swap'];
  const api = ['forward-api-reference', 'build-a-wallet-integration'];
  if (quickstart.includes(section)) location.replace('quickstart/' + location.hash);
  if (api.includes(section)) location.replace('api/' + location.hash);
}

function addCopyButton(button, label, readText) {
  if (!navigator.clipboard) return;
  button.hidden = false;
  button.setAttribute('aria-live', 'polite');
  let reset;
  button.addEventListener('click', async () => {
    clearTimeout(reset);
    try {
      await navigator.clipboard.writeText(await readText());
      button.textContent = 'Copied';
    } catch {
      button.textContent = 'Select text to copy';
    }
    reset = setTimeout(() => { button.textContent = label; }, 2000);
  });
}

const guideButton = document.getElementById('copy-guide');
if (guideButton) {
  addCopyButton(guideButton, guideButton.textContent, async () => {
    const response = await fetch(document.getElementById('agent-source').href);
    if (!response.ok) throw new Error('Guide unavailable');
    return response.text();
  });
}

const languages = { 'language-bash': 'Bash', 'language-powershell': 'PowerShell', 'language-text': 'SHA-256' };
for (const code of document.querySelectorAll('pre > code')) {
  const bar = document.createElement('div');
  bar.className = 'code-bar';
  bar.textContent = languages[code.className] || 'Code';
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = 'Copy';
  button.hidden = true;
  button.setAttribute('aria-label', 'Copy ' + bar.textContent);
  bar.append(button);
  code.parentElement.before(bar);
  addCopyButton(button, 'Copy', () => code.textContent);
}

const mobile = matchMedia('(max-width: 760px)');
const sections = document.getElementById('sections');
function sizeSections() { sections.open = !mobile.matches; }
sizeSections();
mobile.addEventListener('change', sizeSections);
