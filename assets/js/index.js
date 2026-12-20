/* Page-specific JavaScript: index. */
document.documentElement.dataset.page = "index";
const menuButton = document.querySelector('.menu-toggle');
    const navLinks = document.querySelector('.nav-links');
    menuButton.addEventListener('click', () => {
      const open = navLinks.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', String(open));
    });
    navLinks.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      navLinks.classList.remove('open');
      menuButton.setAttribute('aria-expanded', 'false');
    }));
    const search = document.getElementById('chapterSearch');
    const chapters = [...document.querySelectorAll('.chapter')];
    const parts = [...document.querySelectorAll('[data-part]')];
    const noResults = document.getElementById('noResults');
    search.addEventListener('input', () => {
      const term = search.value.trim().toLowerCase();
      let total = 0;
      parts.forEach(part => {
        let visible = 0;
        part.querySelectorAll('.chapter').forEach(chapter => {
          const match = chapter.textContent.toLowerCase().includes(term);
          chapter.hidden = !match;
          if (match) visible++;
        });
        part.hidden = visible === 0;
        total += visible;
      });
      noResults.style.display = total === 0 ? 'block' : 'none';
    });