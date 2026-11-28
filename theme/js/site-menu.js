(() => {
  const button = document.querySelector('.site-menu-toggle');
  const navigation = document.getElementById('site-navigation');
  if (!button || !navigation) return;

  const expanded = () => button.getAttribute('aria-expanded') === 'true';
  button.addEventListener('click', () => {
    button.setAttribute('aria-expanded', String(!expanded()));
  });

  const closeOnEscape = (event) => {
    if (event.key !== 'Escape' || !expanded() || button.getClientRects().length === 0) return;
    button.setAttribute('aria-expanded', 'false');
    button.focus();
  };
  navigation.addEventListener('keydown', closeOnEscape);
  button.addEventListener('keydown', closeOnEscape);
  button.hidden = false;
})();
