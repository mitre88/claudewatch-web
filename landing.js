const translations = globalThis.CW_LANDING_COPY ?? {};
const languagePicker = document.querySelector('#language');
// /es/ and /fr/ are prebuilt pages that keep their own language. The main page follows the visitor's on load.
const pageLanguage = document.documentElement.dataset.locale;
const languageHome = { en: '/', es: '/es/', fr: '/fr/' };
const translatable = [
  ['data-copy', null],
  ['data-alt', 'alt'],
  ['data-label', 'aria-label'],
].flatMap(([key, attribute]) =>
  [...document.querySelectorAll(`[${key}]`)].map((element) => ({
    element,
    attribute,
    key: element.getAttribute(key),
    english: attribute ? element.getAttribute(attribute) : element.textContent,
  }))
);

function savedLanguage() {
  try {
    return localStorage.getItem('cw_lang');
  } catch {
    return null;
  }
}

function initialLanguage() {
  const supported = ['en', ...Object.keys(translations)];
  const preferred = [savedLanguage(), ...navigator.languages];
  return preferred.map((value) => value?.split('-')[0]).find((value) => supported.includes(value)) ?? 'en';
}

// The guides block comes prebuilt in each language. The main page keeps the others as templates.
const content = document.querySelector('[data-content]');
const contentInEnglish = [...content.childNodes];
const copyStatus = document.createElement('p');
copyStatus.className = 'sr-only';
copyStatus.setAttribute('role', 'status');
document.body.append(copyStatus);

function showContent(language) {
  const template = document.querySelector(`template[data-content-lang="${language}"]`);
  content.replaceChildren(...(template ? template.content.cloneNode(true).childNodes : contentInEnglish));
  showDailyTip();
}

function showDailyTip() {
  const tips = [...content.querySelectorAll('[data-daily] > li')];
  const today = new Date();
  const day = Math.round(Date.UTC(today.getFullYear(), today.getMonth(), today.getDate()) / 864e5);
  for (const [index, tip] of tips.entries()) tip.hidden = index !== day % tips.length;
  for (const button of content.querySelectorAll('[data-copy-code]')) button.hidden = !navigator.clipboard?.writeText;
}

content.addEventListener('click', async (event) => {
  const button = event.target.closest('[data-copy-code]');
  if (!button || 'copied' in button.dataset) return;
  const code = button.closest('.code').querySelector('code');
  const label = button.textContent;
  try {
    await navigator.clipboard.writeText(code.textContent);
  } catch {
    getSelection().selectAllChildren(code);
    return;
  }
  button.dataset.copied = '';
  button.textContent = copyStatus.textContent = button.dataset.copiedLabel;
  setTimeout(() => {
    delete button.dataset.copied;
    button.textContent = label;
    copyStatus.textContent = '';
  }, 1600);
});

function showLanguage(language) {
  document.documentElement.lang = language;
  globalThis.showPartners?.(language);
  languagePicker.value = language;
  showContent(language);

  for (const link of document.querySelectorAll('[data-href-es]')) {
    link.dataset.hrefEn ??= link.getAttribute('href');
    link.setAttribute('href', language === 'es' ? link.dataset.hrefEs : link.dataset.hrefEn);
  }

  for (const { element, attribute, key, english } of translatable) {
    const copy = translations[language]?.[key] ?? english;
    if (attribute) {
      element.setAttribute(attribute, copy);
    } else if (!element.hasAttribute('data-copied')) {
      element.textContent = copy;
    }
  }
}

showDailyTip();

if (Object.keys(translations).length) {
  languagePicker.closest('label').hidden = false;
  if (pageLanguage) {
    languagePicker.value = pageLanguage;
  } else {
    showLanguage(initialLanguage());
  }
  languagePicker.addEventListener('change', () => {
    const language = languagePicker.value;
    try {
      localStorage.setItem('cw_lang', language);
    } catch {
      // The chosen page still opens when storage is disabled.
    }
    if (!pageLanguage && language === 'en') {
      // Already at the English address. Reloading it would detect the language again.
      showLanguage(language);
      return;
    }
    location.href = languageHome[language];
  });
  // Going back can restore the picker as it was left, so match it to the page again.
  addEventListener('pageshow', () => {
    languagePicker.value = document.documentElement.lang;
  });
}

// Use a verified storefront when the browser specifies a supported region.
const storefronts = new Set(['au', 'br', 'ca', 'cn', 'de', 'es', 'fr', 'gb', 'hk', 'in', 'jp', 'kr', 'mx', 'tw', 'us']);
const browserRegion = new Intl.Locale(navigator.language).region?.toLowerCase();
if (storefronts.has(browserRegion)) {
  for (const link of document.querySelectorAll('.store-link')) {
    const url = new URL(link.href);
    url.pathname = `/${browserRegion}${url.pathname}`;
    link.href = url.href;
  }
}

const gallery = document.querySelector('.preview-controls');
const previews = document.querySelectorAll('[data-screen]');
gallery.hidden = false;
gallery.addEventListener('click', (event) => {
  const control = event.target.closest('[data-preview]');
  if (!control) return;

  for (const button of gallery.querySelectorAll('button')) {
    button.setAttribute('aria-pressed', String(button === control));
  }
  for (const preview of previews) {
    const active = preview.dataset.screen === control.dataset.preview;
    preview.classList.toggle('is-active', active);
    preview.setAttribute('aria-hidden', String(!active));
  }
});

for (const button of document.querySelectorAll('[data-copy-command]')) {
  if (!navigator.clipboard?.writeText) continue;

  const command = button.previousElementSibling;
  const status = button.nextElementSibling;
  let resetTimer;
  button.hidden = false;
  button.addEventListener('click', async () => {
    const dictionary = translations[document.documentElement.lang];
    try {
      await navigator.clipboard.writeText(command.textContent);
      const copied = dictionary?.copied ?? 'Copied';
      button.dataset.copied = '';
      button.textContent = copied;
      status.className = 'sr-only';
      status.textContent = copied;
      clearTimeout(resetTimer);
      resetTimer = setTimeout(() => {
        delete button.dataset.copied;
        button.textContent = translations[document.documentElement.lang]?.copy ?? 'Copy';
        status.textContent = '';
      }, 1600);
    } catch {
      const range = document.createRange();
      range.selectNodeContents(command);
      const selection = window.getSelection();
      selection?.removeAllRanges();
      selection?.addRange(range);
      status.className = 'command-error';
      status.textContent = dictionary?.copy_error ?? 'Select and copy the command manually.';
    }
  });
}
