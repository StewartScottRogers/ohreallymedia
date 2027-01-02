/* The org chart as a tree that works like a folder explorer. Without this script the page shows everything as nested
   lists: every role, its details and every sub-agent. With it:
   - a role that has others under it gets an arrow that opens or closes it; Shift-click opens its whole branch;
   - choosing a name shows its details in a panel beside the tree, or under its line on a narrow screen;
   - a double-click on a name opens or closes it, as its arrow does;
   - "Expand all" and "Collapse all" stand above the tree. "Collapse all" closes every branch under the first role
     and leaves that role open, so the next level and its arrow stay on the page;
   - the keys are those of the ARIA tree pattern: Up and Down move, Right opens or goes to the first role under it,
     Left closes or goes to the role above, Home and End, Enter or Space choose, * opens the whole branch, and a letter
     goes to the next name that starts with it;
   - an address that ends in the id of a role (#repository-curl) opens the tree down to that role and chooses it.
   The page opens at the reporting lines: every role that has a role under it is open, and a role that has only
   folders of sub-agents under it, like each folder, is closed. Each item says its level and its place among those
   beside it (aria-level, aria-posinset, aria-setsize), so a screen reader can follow who is under whom. */
(() => {
  'use strict';
  const tree = document.querySelector('ul.org');
  if (!tree) return;
  const explorer = tree.parentElement;
  const items = [...tree.querySelectorAll('li')];
  const root = items[0];

  const rowOf = item => item.querySelector(':scope > .row');
  const nameOf = item => rowOf(item).querySelector('.name').textContent;
  const hasBelow = item => item.hasAttribute('aria-expanded');
  const isOpen = item => item.getAttribute('aria-expanded') === 'true';
  const above = item => item.parentElement.closest('li');
  const below = item => [...item.querySelectorAll(':scope > ul > li')];
  function shown(item) {
    for (let parent = above(item); parent; parent = above(parent)) if (!isOpen(parent)) return false;
    return true;
  }

  function made(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text) element.textContent = text;
    return element;
  }

  /* The tree's roles. The name of each item is its own line, not the lines of everything under it. */
  tree.setAttribute('role', 'tree');
  tree.setAttribute('aria-label', 'Who reports to whom');
  items.forEach((item, index) => {
    const row = rowOf(item);
    row.id = `org-row-${index + 1}`;
    item.setAttribute('role', 'treeitem');
    item.setAttribute('aria-labelledby', row.id);
    item.setAttribute('aria-selected', 'false');
    item.tabIndex = -1;
    const beside = [...item.parentElement.children];
    let level = 1;
    for (let parent = above(item); parent; parent = above(parent)) level += 1;
    item.setAttribute('aria-level', String(level));
    item.setAttribute('aria-posinset', String(beside.indexOf(item) + 1));
    item.setAttribute('aria-setsize', String(beside.length));
    const list = item.querySelector(':scope > ul');
    if (list) {
      list.setAttribute('role', 'group');
      item.setAttribute('aria-expanded', String(!item.classList.contains('group') && !!list.querySelector(':scope > li:not(.group)')));
      const arrow = made('span', 'twisty');
      arrow.setAttribute('aria-hidden', 'true');
      row.prepend(arrow);
    }
  });

  const status = made('p', 'visually-hidden');
  status.setAttribute('aria-live', 'polite');
  const panel = made('div', 'org-panel');
  panel.setAttribute('role', 'region');
  panel.setAttribute('aria-label', 'Details of the chosen role');
  panel.setAttribute('aria-live', 'polite');

  /* The one item the Tab key reaches; the arrow keys move it. */
  let current = root;
  function setCurrent(item, focus) {
    current.tabIndex = -1;
    current = item;
    current.tabIndex = 0;
    if (focus) {
      current.focus({ preventScroll: true });
      rowOf(current).scrollIntoView({ block: 'nearest' });
    }
  }

  function setOpen(item, open) {
    if (!hasBelow(item)) return;
    item.setAttribute('aria-expanded', String(open));
    if (!open && item !== current && item.contains(current)) setCurrent(item, tree.contains(document.activeElement));
  }

  /* An item and everything under it, at every depth. */
  function setBranch(item, open) {
    [item, ...item.querySelectorAll('li')].forEach(each => setOpen(each, open));
  }

  function select(item) {
    items.forEach(each => each.setAttribute('aria-selected', String(each === item)));
    const heading = made('h3');
    [...rowOf(item).childNodes].filter(node => !(node.classList && node.classList.contains('twisty')))
      .forEach(node => heading.append(node.cloneNode(true)));
    const details = item.querySelector(':scope > .details');
    panel.replaceChildren(heading, ...(details ? details.cloneNode(true).childNodes : []));
  }

  /* Opens the tree down to the item named in the address, and chooses it. */
  function reveal() {
    let target = null;
    try { target = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (error) { return false; }
    if (!target || !items.includes(target)) return false;
    for (let parent = above(target); parent; parent = above(parent)) setOpen(parent, true);
    select(target);
    setCurrent(target, true);
    rowOf(target).scrollIntoView({ block: 'center' });
    return true;
  }

  tree.addEventListener('click', event => {
    const item = event.target.closest('li');
    if (!item || event.target.closest('.details')) return;
    if (event.target.closest('.twisty')) {
      if (event.shiftKey) setBranch(item, true); else setOpen(item, !isOpen(item));
      setCurrent(item, true);
    } else if (event.target.closest('.row')) {
      select(item);
      setCurrent(item, true);
      clicked = item;
    }
  });

  /* A double-click on a name opens or closes it. The first click chooses the name, and on a narrow screen that moves
     the lines (the details of one role close and those of another open), so the second click can land somewhere
     else: it counts for the name that took the first click, and does nothing to what is now under the pointer. */
  let clicked = null;
  document.addEventListener('click', event => {
    if (event.detail < 2) { clicked = null; return; }
    if (!clicked) return;
    event.preventDefault();
    event.stopPropagation();
    if (event.detail === 2) setOpen(clicked, !isOpen(clicked));
  }, true);
  /* Nor does it mark the name as selected text. */
  document.addEventListener('mousedown', event => {
    if (event.detail > 1 && clicked) event.preventDefault();
  }, true);

  tree.addEventListener('focusin', event => {
    if (items.includes(event.target) && event.target !== current) setCurrent(event.target, false);
  });

  tree.addEventListener('keydown', event => {
    if (event.ctrlKey || event.altKey || event.metaKey || event.target.closest('.details')) return;
    const item = event.target.closest('li');
    if (!item) return;
    const visible = items.filter(shown);
    const at = visible.indexOf(item);
    const key = event.key;
    let to = null;
    if (key === 'ArrowDown') to = visible[at + 1];
    else if (key === 'ArrowUp') to = visible[at - 1];
    else if (key === 'Home') to = visible[0];
    else if (key === 'End') to = visible[visible.length - 1];
    else if (key === 'ArrowRight') {
      if (hasBelow(item) && !isOpen(item)) setOpen(item, true); else to = below(item)[0];
    } else if (key === 'ArrowLeft') {
      if (hasBelow(item) && isOpen(item)) setOpen(item, false); else to = above(item);
    } else if (key === 'Enter' || key === ' ') select(item);
    else if (key === '*') setBranch(item, true);
    else if (key.length === 1) {
      const letter = key.toLowerCase();
      to = [...visible.slice(at + 1), ...visible.slice(0, at)].find(each => nameOf(each).toLowerCase().startsWith(letter));
      if (!to) return;
    } else return;
    event.preventDefault();
    if (to) setCurrent(to, true);
  });

  function button(text, action) {
    const element = made('button', '', text);
    element.type = 'button';
    element.addEventListener('click', action);
    return element;
  }

  const controls = made('div', 'org-controls');
  controls.setAttribute('role', 'group');
  controls.setAttribute('aria-label', 'The whole chart');
  controls.append(
    button('Expand all', () => { setBranch(root, true); status.textContent = 'The whole chart is open.'; }),
    button('Collapse all', () => {
      root.querySelectorAll('li').forEach(each => setOpen(each, false));
      setOpen(root, true);
      status.textContent = `Every branch under ${nameOf(root)} is closed.`;
    }));
  const hint = made('p', 'org-hint',
    'Choose a name to see what it does and where its work is. An arrow opens or closes what is under it.');

  explorer.before(controls, hint, status);
  explorer.append(panel);
  explorer.classList.add('tree');
  current.tabIndex = 0;
  select(root);
  reveal();
  window.addEventListener('hashchange', reveal);
})();
