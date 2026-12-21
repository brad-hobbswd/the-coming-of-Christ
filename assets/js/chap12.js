/* Page-specific JavaScript: chap12. */
document.documentElement.dataset.page = "chap12";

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
  "The Trumpet in Biblical History",
  "The Structure of the Seven Trumpets",
  "The First Trumpet: Judgment Upon the Earth",
  "The Second Trumpet: Judgment Upon the Sea",
  "The Third Trumpet: The Waters Made Bitter",
  "The Fourth Trumpet: Darkness in the Heavens",
  "The Fifth Trumpet: The Opening of the Abyss",
  "The Sixth Trumpet: Judgment at the Euphrates",
  "The Interlude Before the Seventh Trumpet",
  "The Seventh Trumpet: The Kingdom Proclaimed",
  "The Worship of Heaven and the Judgment of the Nations",
  "The Temple Opened and the Ark Revealed",
  "Are the Seven Trumpets the Same as the Last Trumpet?",
  "The Seven Trumpets and the Day of the Lord",
  "The Trumpets and the Faithfulness of God’s People",
  "Historical Interpretations of the Trumpets",
  "The Kingdom That Cannot Be Overthrown",
  "Conclusion: The Announcement of the Coming King"
]);

const article = document.querySelector(".paper");
if (article) {
  const paragraphs = [...article.querySelectorAll(":scope > p")];
  paragraphs.forEach((paragraph, index) => {
    const text = paragraph.textContent.trim();
    if (sectionHeadings.has(text)) paragraph.classList.add("section-label");
    if (text.startsWith("“") && text.endsWith("”")) paragraph.classList.add("scripture-quote");
    if (text.startsWith("The next chapter will examine")) paragraph.classList.add("chapter-closing");
  });
}
