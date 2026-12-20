// Copy buttons for code samples, and App Store links for the reader's country.
const storefronts = new Set(['au', 'br', 'ca', 'cn', 'de', 'es', 'fr', 'gb', 'hk', 'in', 'jp', 'kr', 'mx', 'tw', 'us']);
const region = new Intl.Locale(navigator.language).region?.toLowerCase();
if (storefronts.has(region)) {
  for (const link of document.querySelectorAll('.store-link')) {
    const url = new URL(link.href);
    url.pathname = `/${region}${url.pathname}`;
    link.href = url.href;
  }
}

if (navigator.clipboard?.writeText) {
  const status = document.createElement('p');
  status.className = 'visually-hidden';
  status.setAttribute('role', 'status');
  document.body.append(status);
  for (const [index, button] of document.querySelectorAll('[data-copy-code]').entries()) {
    const label = button.textContent;
    const code = button.closest('.code').querySelector('code');
    let timer;
    code.id ||= `sample-${index + 1}`;
    button.setAttribute('aria-describedby', code.id);
    button.hidden = false;
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(code.textContent);
      } catch {
        getSelection().selectAllChildren(code);
        return;
      }
      button.dataset.copied = '';
      button.textContent = button.dataset.copiedLabel;
      status.textContent = button.dataset.copiedLabel;
      clearTimeout(timer);
      timer = setTimeout(() => {
        delete button.dataset.copied;
        button.textContent = label;
        status.textContent = '';
      }, 1600);
    });
  }
}

// The index starts closed on small screens, so the short answer comes first.
const toc = document.querySelector('.toc details');
if (toc) {
  const wide = matchMedia('(min-width: 1021px)');
  toc.open = wide.matches;
  wide.addEventListener('change', () => { toc.open = wide.matches; });
  toc.querySelector('summary').addEventListener('click', (event) => {
    if (wide.matches) event.preventDefault();
  });
}
