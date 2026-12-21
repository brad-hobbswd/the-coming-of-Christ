/* Page-specific JavaScript: chap18. */
document.documentElement.dataset.page = "chap18";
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
  "The Question at the Center of Biblical Eschatology",
  "The Promise of Christ’s Return",
  "The Ascension and the Promise of His Visible Return",
  "The Coming of the Son of Man in Matthew 24",
  "The Gathering of the Saints in First Thessalonians",
  "The Transformation of Living Believers",
  "The Order of Events in Second Thessalonians",
  "The Meaning of Christ Appearing a Second Time",
  "The Appearing of Christ in Revelation 19",
  "The Question of One Return",
  "The Argument for Distinct Stages",
  "Does Scripture Teach a Third Coming?",
  "The Relationship Between the Resurrection and the Return",
  "The Day of the Lord and the Coming of Christ",
  "The Meaning of Christ’s Coming",
  "What Can Be Established with Confidence?",
  "The Danger of Forcing Scripture into a System",
  "The Return of Christ as the Hope of the Church",
  "Conclusion: The Promise of His Coming Stands"
]);
const article = document.querySelector(".paper");
if (article) [...article.querySelectorAll(":scope > p")].forEach(p => {
  const value = p.textContent.trim();
  if (sectionHeadings.has(value)) p.classList.add("section-label");
  if (value.startsWith("“") || value.startsWith('"')) p.classList.add("scripture-quote");
  if (value.startsWith("The next chapter will examine")) p.classList.add("chapter-closing");
});
