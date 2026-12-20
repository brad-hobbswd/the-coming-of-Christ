/* Page-specific JavaScript: part1. */
document.documentElement.dataset.page = "part1";
const b=document.querySelector('.menu'),n=document.querySelector('.navlinks');b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o)});