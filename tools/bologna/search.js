'use strict';
{
  const byId = id => document.getElementById(id);
  const q = byId('q'), degree = byId('degree'), type = byId('type');
  const normalize = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const topics = new Map([...document.querySelectorAll('[data-key]')].map(el =>
    [el.dataset.key, { el, text: normalize(el.querySelector('a').textContent) }]));
  const courses = [...document.querySelectorAll('[data-id]')].map(el => ({
    el, text: normalize(el.textContent), keys: el.dataset.keys.split(' ').filter(Boolean)
  }));
  const sections = document.querySelectorAll('main section');
  function update() {
    const terms = normalize(q.value).trim().split(/\s+/);
    const matches = text => terms.every(w => text.includes(w));
    const found = new Set();
    let total = 0;
    for (const {el, text, keys} of courses) {
      const {level, type: kind} = el.dataset;
      el.hidden = true;
      if ((degree.value && degree.value !== level) || (type.value && type.value !== kind)) continue;
      if (matches(text)) {
        el.hidden = false;
        keys.forEach(key => found.add(key));
      } else {
        for (const key of keys) {
          if (matches(text + ' ' + topics.get(key).text)) {
            el.hidden = false;
            found.add(key);
          }
        }
      }
      if (!el.hidden) total++;
    }
    for (const [k, {el}] of topics) el.hidden = !found.has(k);
    for (const section of sections) {
      const n = section.querySelectorAll('li:not([hidden])').length;
      section.hidden = !n;
      section.querySelector('small').textContent = n + (n === 1 ? ' entry' : ' entries');
    }
    byId('count').textContent = total ? total + (total === 1 ? ' entry' : ' entries') + ' · ' +
      found.size + (found.size === 1 ? ' topic' : ' topics') : 'No matches. Try fewer words or reset the filters.';
  }
  document.querySelector('.filters').hidden = false;
  q.addEventListener('input', update);
  degree.addEventListener('change', update);
  type.addEventListener('change', update);
  byId('clear').addEventListener('click', () => {
    q.value = degree.value = type.value = '';
    update();
    q.focus();
  });
  update();
}
