/* Page-specific JavaScript: final conclusion. */
document.documentElement.dataset.page = "conclude";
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
  "The Story Does Not End Here",
  "The Promise Began with Jesus",
  "The Resurrection Is Central to the Promise",
  "The Gathering of God’s People",
  "Judgment Will Not Have the Final Word over the Redeemed",
  "The Kingdom Will Be Established in Fullness",
  "The New Creation Is the Final Hope",
  "What We Know and What We Must Continue to Examine",
  "The Church Must Live in Expectation",
  "The Final Invitation",
  "Even So, Come, Lord Jesus"
]);
const article = document.querySelector(".paper");
if (article) {
  [...article.querySelectorAll(":scope > p")].forEach(paragraph => {
    const value = paragraph.textContent.trim();
    if (sectionHeadings.has(value)) paragraph.classList.add("section-label");
    if (value.startsWith("“") || value.startsWith('"')) paragraph.classList.add("scripture-quote");
    if (value.startsWith("1. Jesus Christ personally promised")) paragraph.classList.add("numbered-summary");
    if (value === "The promise stands." || value === "Even so, come, Lord Jesus.") paragraph.classList.add("closing-line");
    if (value.startsWith("Primary Scriptures:")) paragraph.classList.add("primary-scriptures");
  });
  const paragraphs = [...article.querySelectorAll(":scope > p")];
  const finalPrayer = paragraphs.find(p => p.textContent.trim().startsWith("“He which testifieth these things"));
  if (finalPrayer) finalPrayer.classList.add("final-prayer");
  const headings = [...article.querySelectorAll(":scope > h2")];
  headings.forEach(h => {
    const value = h.textContent.trim();
    if (value === "END OF MAIN MANUSCRIPT") h.classList.add("end-marker");
    if (value === "THE COMING OF CHRIST") h.classList.add("book-colophon");
  });
}
