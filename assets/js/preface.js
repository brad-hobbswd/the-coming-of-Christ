/* Page-specific JavaScript: preface. */
document.documentElement.dataset.page = "preface";
const b=document.querySelector('.menu'),n=document.querySelector('.navlinks');b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o)});