(() => {
  const field = document.getElementById('page-filter');
  const filter = field.parentElement;
  const status = filter.querySelector('.filter-status');
  const index = document.querySelector('#page-index > ul');

  function filterTree(list, query) {
    let found = false;
    for (const item of list.children) {
      const titleMatches = item.firstElementChild.textContent.toLowerCase().includes(query);
      const branch = item.querySelector(':scope > ul');
      const branchMatches = branch && filterTree(branch, titleMatches ? '' : query);
      const visible = titleMatches || branchMatches;
      item.hidden = !visible;
      found ||= visible;
    }
    return found;
  }

  function update() {
    const found = filterTree(index, field.value.trim().toLowerCase());
    status.textContent = found ? '' : 'No matching pages';
  }

  field.addEventListener('input', update);
  update();
  filter.hidden = false;
})();
