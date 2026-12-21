/* Page-specific JavaScript: chap15. */
document.documentElement.dataset.page = "chap15";

const menuButton = document.querySelector(".menu");
const navLinks = document.querySelector(".navlinks");
if (menuButton && navLinks) {
  menuButton.addEventListener("click", () => {
    const expanded = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!expanded));
    navLinks.classList.toggle("open", !expanded);
  });
}

const sectionHeadings = new Set([
  "The Thousand Years in Revelation 20",
  "The First Resurrection",
  "What Does the First Resurrection Mean?",
  "The Reign of Christ",
  "The Old Testament Promise of the Coming Kingdom",
  "The Millennium and the Promises to Israel",
  "The Difference Between the Millennium and the Eternal Kingdom",
  "The Release of Satan and the Final Rebellion",
  "The Binding of Satan and the Present Age",
  "The Relationship Between the First Resurrection and First Corinthians 15",
  "The First Resurrection and the Second Death",
  "The Kingdom and the Defeat of Death",
  "Conclusion: The Reign of Christ and the Hope of Resurrection"
]);

const article = document.querySelector(".paper");
if (article) {
  [...article.querySelectorAll(":scope > p")].forEach(paragraph => {
    const value = paragraph.textContent.trim();
    if (sectionHeadings.has(value)) paragraph.classList.add("section-label");
    if (value.startsWith("“") || value.startsWith('"')) paragraph.classList.add("scripture-quote");
    if (value.startsWith("The next chapter will examine")) paragraph.classList.add("chapter-closing");
  });
}
