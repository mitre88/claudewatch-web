// Keep one live footer when the visitor switches languages in place.
const partnerBlock = document.querySelector('[data-partners]');
if (partnerBlock) {
  const original = partnerBlock.querySelector('.partner-sites');
  globalThis.showPartners = (lang) => {
    const other = document.querySelector(`template[data-partners-lang="${lang}"]`);
    partnerBlock.replaceChildren(other ? other.content.cloneNode(true) : original);
  };
}
