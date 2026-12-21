/* Page-specific JavaScript: chap14. */
document.documentElement.dataset.page = "chap14";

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
  "The Promise of His Visible Return",
  "The Meaning of the Appearing of Christ",
  "The Rider on the White Horse",
  "His Eyes as a Flame of Fire",
  "The Name Called the Word of God",
  "The Armies of Heaven",
  "The Sword That Proceeds From His Mouth",
  "King of Kings and Lord of Lords",
  "The Judgment of the Nations",
  "The Connection With Zechariah 14",
  "The Destruction of the Powers of Darkness",
  "The Glorious Appearing and the Day of the Lord",
  "The Historical Witness of the Early Church",
  "The Victory of Christ and the Hope of the Believer",
  "Conclusion: The King Will Return"
]);

const article = document.querySelector(".paper");
if (article) {
  [...article.querySelectorAll(":scope > p")].forEach(paragraph => {
    const value = paragraph.textContent.trim();
    if (sectionHeadings.has(value)) paragraph.classList.add("section-label");
    if (value.startsWith("“") || value.startsWith('"')) paragraph.classList.add("scripture-quote");
    if (value.startsWith("The following chapter will examine")) paragraph.classList.add("chapter-closing");
  });
}
