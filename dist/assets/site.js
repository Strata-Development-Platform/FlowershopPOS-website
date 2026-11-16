const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#site-nav");
const mobile = matchMedia("(max-width: 740px)");

function setMenu(open) {
  menuToggle.setAttribute("aria-expanded", String(open));
  navigation.hidden = mobile.matches && !open;
}

menuToggle.hidden = false;
setMenu(false);
mobile.addEventListener("change", () => setMenu(false));
menuToggle.addEventListener("click", () => {
  setMenu(menuToggle.getAttribute("aria-expanded") !== "true");
});
navigation.addEventListener("click", (event) => {
  if (mobile.matches && event.target.closest("a")) setMenu(false);
});
document.querySelector(".site-header").addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
    setMenu(false);
    menuToggle.focus();
  }
});
