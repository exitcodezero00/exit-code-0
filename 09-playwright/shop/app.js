const PER_PAGE = 8;
const $ = (id) => document.getElementById(id);
const money = (value) => "$" + value.toFixed(2);
let products = [];
let page = 1;
let cart = 0;

const ICONS = {
  Headphones: `<path d="M22 62V48a28 28 0 0 1 56 0v14" fill="none" stroke-width="8"/>
    <rect x="14" y="54" width="20" height="30" rx="8"/>
    <rect x="66" y="54" width="20" height="30" rx="8"/>`,
  Lamps: `<path d="M32 16h36l14 36H18z"/><rect x="46" y="52" width="8" height="30"/>
    <rect x="28" y="80" width="44" height="9" rx="4"/>`,
  Mugs: `<rect x="20" y="24" width="48" height="60" rx="10"/>
    <path d="M68 38h6a14 14 0 0 1 0 28h-6" fill="none" stroke-width="8"/>`,
  Backpacks: `<path d="M38 24v-6a12 12 0 0 1 24 0v6" fill="none" stroke-width="7"/>
    <rect x="22" y="22" width="56" height="68" rx="20"/>
    <rect x="33" y="56" width="34" height="22" rx="7" fill="#fff6" stroke="none"/>`,
  Keyboards: `<rect x="8" y="30" width="84" height="44" rx="8"/>
    <path d="M18 43h64M18 54h64" stroke="#fff9" stroke-width="6"
      stroke-dasharray="8 4"/><path d="M30 65h40" stroke="#fff9" stroke-width="6"/>`,
};

function picture(p) {
  const color = `hsl(${p.hue} 65% 52%)`;
  return `<svg viewBox="0 0 100 100" aria-hidden="true" fill="${color}"
    stroke="${color}">${ICONS[p.category]}</svg>`;
}

function card(p) {
  const element = document.createElement("article");
  const off = p.was ? Math.round(100 * (1 - p.price / p.was)) : 0;
  const stock = p.stock.split(" ")[0].toLowerCase();
  element.innerHTML = `${picture(p)}
    ${p.was ? `<span class="badge">-${off}%</span>` : ""}
    <h2>${p.name}</h2>
    <p><span class="price" data-testid="price">${money(p.price)}</span>
      ${p.was ? `<s data-testid="was">${money(p.was)}</s>` : ""}</p>
    <p class="stock ${stock}" data-testid="stock">${p.stock}</p>
    <div><button class="more">Details</button>
      <button class="add">Add to cart</button></div>`;
  element.querySelector(".more").onclick = () => showDetails(p);
  const add = element.querySelector(".add");
  add.disabled = p.stock === "Out of stock";
  add.onclick = () => addToCart(p);
  return element;
}

function addToCart(p) {
  const ok = p.units > 0;
  if (ok) $("cart").textContent = `Cart: ${++cart}`;
  $("toast").textContent = ok ? "Added to cart" : "Sorry, sold out";
  $("toast").className = ok ? "ok" : "error";
}

function showDetails(p) {
  $("toast").textContent = "";
  $("title").textContent = p.name;
  $("history").innerHTML = p.history.map(([date, price]) =>
    `<tr><td>${date}</td><td data-testid="old-price">${money(price)}</td></tr>`
  ).join("");
  $("details").showModal();
}

function render() {
  const category = $("category").value;
  const found = products.filter((p) =>
    (category === "All" || p.category === category) && (!$("sale").checked || p.was));
  const pages = Math.max(1, Math.ceil(found.length / PER_PAGE));
  $("count").textContent = `${found.length} products found`;
  $("products").replaceChildren(
    ...found.slice((page - 1) * PER_PAGE, page * PER_PAGE).map(card));
  $("page").textContent = `Page ${page} of ${pages}`;
  $("prev").disabled = page === 1;
  $("next").disabled = page === pages;
}

function filter() {
  page = 1;
  render();
}

$("category").onchange = filter;
$("sale").onchange = filter;
$("prev").onclick = () => { page -= 1; render(); };
$("next").onclick = () => { page += 1; render(); };

// A short delay, like a slow API: the products are not in the HTML.
fetch("products.json").then((r) => r.json()).then((data) => setTimeout(() => {
  products = data;
  const names = ["All", ...new Set(data.map((p) => p.category).sort())];
  $("category").replaceChildren(...names.map((name) => new Option(name)));
  render();
}, 800));
