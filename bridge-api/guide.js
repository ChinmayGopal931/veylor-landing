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
addCopyButton(guideButton, guideButton.textContent, async () => {
  const response = await fetch('llms.txt');
  if (!response.ok) throw new Error('Guide unavailable');
  return response.text();
});

for (const code of document.querySelectorAll('pre > code.language-bash')) {
  const bar = document.createElement('div');
  bar.className = 'code-bar';
  bar.textContent = 'Bash';
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = 'Copy';
  button.hidden = true;
  button.setAttribute('aria-label', 'Copy shell commands');
  bar.append(button);
  code.parentElement.before(bar);
  addCopyButton(button, 'Copy', () => code.textContent);
}

const mobile = matchMedia('(max-width: 760px)');
const sections = document.getElementById('sections');
function sizeSections() { sections.open = !mobile.matches; }
sizeSections();
mobile.addEventListener('change', sizeSections);
