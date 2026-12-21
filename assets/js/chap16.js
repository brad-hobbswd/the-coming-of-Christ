/* Page-specific JavaScript: chap16. */
document.documentElement.dataset.page = "chap16";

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
  "The Great White Throne",
  "The Dead Stand Before God",
  "The Books and the Book of Life",
  "The Resurrection of the Dead",
  "Daniel’s Prophecy of the Resurrection",
  "Jesus’ Teaching Concerning the Two Outcomes",
  "The First Resurrection and the Final Resurrection",
  "The Second Death",
  "Death and Hell Cast Into the Lake of Fire",
  "The Judgment Seat of Christ and the Great White Throne",
  "The Justice of God’s Final Judgment",
  "The Final Judgment and the Defeat of Evil",
  "The Book of Life and the Hope of Salvation",
  "Historical Christian Understanding of the Final Judgment",
  "The Final Resurrection and the New Creation",
  "Conclusion: Death Will Not Have the Final Word"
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
