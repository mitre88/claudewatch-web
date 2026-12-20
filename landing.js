const translations = globalThis.CW_LANDING_COPY ?? {};
const languagePicker = document.querySelector('#language');
// /es/ and /fr/ are prebuilt pages. They keep their own language and link to the others.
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

function showLanguage(language) {
  document.documentElement.lang = language;
  languagePicker.value = language;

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

if (Object.keys(translations).length) {
  languagePicker.closest('label').hidden = false;
  if (pageLanguage) {
    languagePicker.value = pageLanguage;
  } else {
    showLanguage(initialLanguage());
  }
  languagePicker.addEventListener('change', () => {
    try {
      localStorage.setItem('cw_lang', languagePicker.value);
    } catch {
      // The current page still uses the chosen language when storage is disabled.
    }
    if (pageLanguage) {
      location.href = languageHome[languagePicker.value];
    } else {
      showLanguage(languagePicker.value);
    }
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
