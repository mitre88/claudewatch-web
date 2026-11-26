(() => {
  const section = document.querySelector('[data-demo]');
  if (!section) return;

  const controls = section.querySelector('[data-demo-controls]');
  const modeButtons = Array.from(controls.querySelectorAll('[data-demo-target]'));
  const panels = Array.from(section.querySelectorAll('[data-demo-panel]'));

  function setMode(mode) {
    if (section.dataset.demoActive === mode) return;
    section.dataset.demoActive = mode;

    for (const button of modeButtons) {
      button.setAttribute('aria-pressed', String(button.dataset.demoTarget === mode));
    }
    for (const panel of panels) {
      panel.hidden = panel.dataset.demoPanel !== mode;
    }
  }

  for (const button of modeButtons) {
    button.addEventListener('click', () => setMode(button.dataset.demoTarget));
  }
  controls.hidden = false;

  for (const panel of panels) {
    const options = panel.querySelector('[data-demo-options]');
    const choiceButtons = options.querySelectorAll('[data-demo-choice]');
    const results = panel.querySelectorAll('[data-demo-result]');
    const announcement = panel.querySelector('[data-demo-announcement]');

    for (const button of choiceButtons) {
      button.addEventListener('click', () => {
        const choice = button.dataset.demoChoice;
        if (panel.dataset.demoState === choice) return;
        panel.dataset.demoState = choice;

        for (const other of choiceButtons) {
          other.setAttribute('aria-pressed', String(other === button));
        }
        for (const result of results) {
          const active = result.dataset.demoResult === choice;
          result.hidden = !active;
          if (active) {
            announcement.textContent = result.querySelector('[data-demo-message]').textContent.trim();
          }
        }
      });
    }
    options.hidden = false;
  }
})();
