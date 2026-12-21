/* Page-specific JavaScript: chap13. */
document.documentElement.dataset.page = "chap13";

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
  "Marriage as a Covenant Picture in the Old Testament",
  "Jesus Christ as the Bridegroom",
  "The Marriage Parables and the Call to Readiness",
  "The Bridegroom and the Delay of Christ’s Return",
  "The Church as the Bride of Christ",
  "Who Is the Bride?",
  "The Marriage Supper of the Lamb",
  "The Marriage Supper and the Return of Christ",
  "The Wedding Garment and the Righteous Acts of the Saints",
  "The Marriage Celebration and the Kingdom of God",
  "The Bride and the Resurrection",
  "The Marriage of the Lamb and the New Jerusalem",
  "Historical Christian Understanding of the Bride and the Kingdom",
  "Conclusion: The Bride Awaits the King"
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
