const dialog = document.querySelector('#confirmation');
let pending;
document.querySelectorAll('form[data-confirm]').forEach(form => {
  form.addEventListener('submit', event => {
    if (pending?.confirmed && pending.form === form) {
      pending = null;
      return;
    }
    event.preventDefault();
    pending = {form, button:event.submitter};
    document.querySelector('#question').textContent = form.dataset.confirm;
    dialog.showModal();
  });
});
document.querySelector('#back').onclick = () => dialog.close();
document.querySelector('#yes').onclick = () => {
  dialog.close();
  pending.confirmed = true;
  pending.form.requestSubmit(pending.button || undefined);
};
document.querySelector('#add')?.addEventListener('click', () => {
  const n = document.querySelector('#id_form-TOTAL_FORMS');
  const row = document.querySelector('#empty').innerHTML.replaceAll('__prefix__', n.value);
  document.querySelector('#cargo').insertAdjacentHTML('beforeend', row);
  n.value = Number(n.value) + 1;
});
