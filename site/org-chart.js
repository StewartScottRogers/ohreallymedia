/* The org chart's expand and collapse buttons. Without this script the page has no buttons: the whole reporting
   chart is open, and each repository's sub-agent list opens and closes by itself (it is a details element).
   With it, every box that has reports gets a button that shows or hides them, and "Expand all" and "Collapse all"
   for everything under it. The same pair stands above the chart for the whole page, and above the repositories
   for the sub-agent lists. A box stays on the page when its reports are hidden. */
(() => {
  'use strict';
  const chart = document.querySelector('ul.org');
  if (!chart) return;

  const subAgentLists = [...document.querySelectorAll('.org-repositories details')];
  const status = document.createElement('p');
  status.className = 'visually-hidden';
  status.setAttribute('aria-live', 'polite');

  /* A button reads "Expand all" on screen and "Expand all under Chief of Staff" to a screen reader. */
  function button(text, whose, action) {
    const made = document.createElement('button');
    made.type = 'button';
    made.textContent = text;
    const hidden = document.createElement('span');
    hidden.className = 'visually-hidden';
    hidden.textContent = ' ' + whose;
    made.append(hidden);
    made.addEventListener('click', action);
    return made;
  }

  function group(label, ...buttons) {
    const made = document.createElement('div');
    made.className = 'org-controls';
    made.setAttribute('role', 'group');
    made.setAttribute('aria-label', label);
    made.append(...buttons);
    return made;
  }

  /* Every box with reports: its list item, the list of its reports and the button that shows or hides them. */
  const branches = [...chart.querySelectorAll('li')].filter(item => item.querySelector(':scope > ul')).map((item, index) => {
    const reports = item.querySelector(':scope > ul');
    const box = item.querySelector(':scope > .box');
    const name = box.querySelector('strong').textContent;
    const count = reports.children.length;
    reports.id = `org-reports-${index + 1}`;

    const toggle = button(`${count} ${count === 1 ? 'report' : 'reports'}`, `of ${name}`, () => setOpen(branch, reports.hidden));
    toggle.className = 'toggle';
    toggle.setAttribute('aria-expanded', 'true');
    toggle.setAttribute('aria-controls', reports.id);
    const branch = { item, reports, toggle };
    box.append(group(`Reports of ${name}`, toggle,
      button('Expand all', `under ${name}`, () => setBranch(item, true, `Everything under ${name} is shown.`)),
      button('Collapse all', `under ${name}`, () => setBranch(item, false, `Everything under ${name} is hidden.`))));
    return branch;
  });

  function setOpen(branch, open) {
    branch.reports.hidden = !open;
    branch.toggle.setAttribute('aria-expanded', String(open));
  }

  /* A box and every box under it, at every depth. */
  function setBranch(item, open, message) {
    branches.filter(branch => item.contains(branch.item)).forEach(branch => setOpen(branch, open));
    status.textContent = message;
  }

  function setSubAgentLists(open, message) {
    subAgentLists.forEach(list => { list.open = open; });
    status.textContent = message;
  }

  function setPage(open) {
    branches.forEach(branch => setOpen(branch, open));
    setSubAgentLists(open, open ? 'The whole chart and every sub-agent list are shown.'
                                 : 'The whole chart and every sub-agent list are hidden.');
  }

  function scope(text) {
    const made = document.createElement('span');
    made.textContent = text;
    return made;
  }

  if (branches.length) {
    chart.before(group('Whole page', scope('Whole page'),
      button('Expand all', 'on this page', () => setPage(true)),
      button('Collapse all', 'on this page', () => setPage(false))), status);
  }
  if (subAgentLists.length) {
    document.querySelector('.org-repositories').previousElementSibling.before(group('Sub-agent lists', scope('Sub-agent lists'),
      button('Expand all', 'sub-agent lists', () => setSubAgentLists(true, 'Every sub-agent list is shown.')),
      button('Collapse all', 'sub-agent lists', () => setSubAgentLists(false, 'Every sub-agent list is hidden.'))));
  }
})();
