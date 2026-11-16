const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#site-nav");
const mobile = matchMedia("(max-width: 680px)");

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

const demo = document.querySelector(".demo");
const tabList = demo.querySelector(".demo-tabs");
const tabs = [...tabList.querySelectorAll(".demo-tab")];
const panels = tabs.map((tab) => document.querySelector(tab.hash));

function selectTab(index) {
  tabs.forEach((tab, tabIndex) => {
    const active = tabIndex === index;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    panels[tabIndex].hidden = !active;
  });
}

tabList.setAttribute("role", "tablist");
demo.dataset.enhanced = "";
tabs.forEach((tab, index) => {
  const panel = panels[index];
  tab.setAttribute("role", "tab");
  tab.setAttribute("aria-controls", panel.id);
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", tab.id);
  panel.tabIndex = 0;
  tab.addEventListener("click", (event) => {
    event.preventDefault();
    selectTab(index);
  });
  tab.addEventListener("keydown", (event) => {
    const last = tabs.length - 1;
    const nextIndex = {
      ArrowLeft: (index + last) % tabs.length,
      ArrowRight: (index + 1) % tabs.length,
      Home: 0,
      End: last,
      " ": index,
    }[event.key];
    if (nextIndex === undefined) return;
    event.preventDefault();
    selectTab(nextIndex);
    tabs[nextIndex].focus();
  });
});

const initialTab = tabs.findIndex((tab) => tab.hash === location.hash);
selectTab(initialTab >= 0 ? initialTab : 0);
