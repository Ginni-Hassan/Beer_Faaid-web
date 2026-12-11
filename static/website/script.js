const menuToggle = document.querySelector(".menu-toggle");
const mainNav = document.querySelector(".main-nav");


if (menuToggle && mainNav) {
  menuToggle.addEventListener("click", () => {
    const expanded = menuToggle.getAttribute("aria-expanded") === "true";
    menuToggle.setAttribute("aria-expanded", String(!expanded));
    mainNav.classList.toggle("nav-open", !expanded);
  });
}

const categoryButtons = document.querySelectorAll(".category-chip");
const productCards = document.querySelectorAll(".product-card");
const searchInput = document.querySelector("#product-search");
const emptyState = document.querySelector("#empty-state");
let activeCategory = "all";

function filterProducts() {
  if (!productCards.length) return;
  const query = searchInput ? searchInput.value.trim().toLowerCase() : "";
  let visibleCount = 0;
  productCards.forEach((card) => {
    const categoryMatches = activeCategory === "all" || card.dataset.category === activeCategory;
    const searchMatches = card.dataset.name.includes(query);
    card.hidden = !(categoryMatches && searchMatches);
    if (categoryMatches && searchMatches) visibleCount += 1;
  });
  if (emptyState) emptyState.hidden = visibleCount > 0;
}

categoryButtons.forEach((button) => {
  button.addEventListener("click", () => {
    activeCategory = button.dataset.category;
    categoryButtons.forEach((item) => item.classList.toggle("selected", item === button));
    filterProducts();
  });
});

if (searchInput) searchInput.addEventListener("input", filterProducts);

document.querySelectorAll(".save-button").forEach((button) => {
  button.addEventListener("click", () => {
    const saved = button.classList.toggle("saved");
    button.textContent = saved ? "♥" : "♡";
  });
});

const toast = document.querySelector(".basket-toast");
let basketCount = 0;
let toastTimer;

if (toast && toast.classList.contains("visible")) {
  toastTimer = window.setTimeout(() => toast.classList.remove("visible"), 2600);
}

function showToast(message) {
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add("visible");
  window.clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => toast.classList.remove("visible"), 2600);
}

document.querySelectorAll(".add-button").forEach((button) => {
  button.addEventListener("click", () => {
    basketCount += 1;
    const name = button.closest(".product-card").querySelector("h3").textContent;
    showToast(`${name} added to basket · ${basketCount} ${basketCount === 1 ? "item" : "items"}`);
  });
});

const buyerModal = document.querySelector("#buyer-modal");
const buyerButton = document.querySelector("[data-open-buyer]");
if (buyerModal && buyerModal.dataset.hasErrors === "true") {
  buyerModal.showModal();
}

if (buyerButton && buyerModal) {
  buyerButton.addEventListener("click", () => buyerModal.showModal());
}

document.querySelectorAll("[data-close-modal]").forEach((button) => {
  button.addEventListener("click", () => button.closest("dialog").close());
});
