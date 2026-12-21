/* Page-specific JavaScript: chap17. */
document.documentElement.dataset.page = "chap17";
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
  "The Culmination of God’s Redemptive Purpose",
  "The Promise of a New Heaven and a New Earth",
  "Creation Delivered from Corruption",
  "The Heavens and Earth Made New",
  "The New Jerusalem: The Dwelling Place of God",
  "No Temple, for God and the Lamb Are There",
  "The Nations and the Light of the Lamb",
  "God Dwelling with His People",
  "The River of Life and the Tree of Life",
  "No More Curse",
  "The Eternal Kingdom and the Reign of Christ",
  "The Millennium and the Eternal State",
  "The Prophetic Hope of Isaiah",
  "The Faithfulness of the Promise",
  "The Historical Christian Hope of a Renewed Creation",
  "The Final Destination of Redemption",
  "Conclusion: Even So, Come, Lord Jesus",
  "Transition to Chapter Eighteen"
]);
const article = document.querySelector(".paper");
if (article) [...article.querySelectorAll(":scope > p")].forEach(p => {
  const value = p.textContent.trim();
  if (sectionHeadings.has(value)) p.classList.add("section-label");
  if (value.startsWith("“") || value.startsWith('"')) p.classList.add("scripture-quote");
  if (value.startsWith("The next chapter will examine")) p.classList.add("chapter-closing");
});
