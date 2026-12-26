let cart = {};

const cartItems = document.getElementById("cart-items");
const totalEl = document.getElementById("total");

function render() {
    cartItems.innerHTML = "";
    let total = 0;
    const ids = Object.keys(cart);

    if (ids.length === 0) {
        cartItems.innerHTML = '<p class="empty">Cart is empty</p>';
    }

    ids.forEach(id => {
        const item = cart[id];
        total += item.price * item.qty;
        const row = document.createElement("div");
        row.className = "cart-row";
        row.innerHTML = `
            <span>${item.name}</span>
            <span>
                <button onclick="changeQty('${id}', -1)">-</button>
                ${item.qty}
                <button onclick="changeQty('${id}', 1)">+</button>
            </span>
            <span>$${(item.price * item.qty).toFixed(2)}</span>`;
        cartItems.appendChild(row);
    });

    totalEl.textContent = total.toFixed(2);
}

function changeQty(id, delta) {
    cart[id].qty += delta;
    if (cart[id].qty <= 0) delete cart[id];
    render();
}

document.querySelectorAll(".add").forEach(btn => {
    btn.addEventListener("click", () => {
        const id = btn.dataset.id;
        if (cart[id]) {
            cart[id].qty += 1;
        } else {
            cart[id] = { name: btn.dataset.name, price: parseFloat(btn.dataset.price), qty: 1 };
        }
        render();
    });
});

document.getElementById("clear").addEventListener("click", () => {
    cart = {};
    render();
});

document.querySelectorAll(".filter").forEach(btn => {
    btn.addEventListener("click", () => {
        document.querySelectorAll(".filter").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        const cat = btn.dataset.cat;
     card.style.display = (cat === "All" || card.dataset.cat === cat) ? "flex" : "none";        document.querySelectorAll(".card").forEach(card => {
        });
    });
});
//
document.getElementById("checkout").addEventListener("click", () => {
    const items = Object.keys(cart).map(id => ({
        id: parseInt(id), name: cart[id].name, price: cart[id].price, qty: cart[id].qty
    }));
    if (items.length === 0) {
        alert("Your cart is empty. Please add some items first.");
        return;
    }
    sessionStorage.setItem("cart", JSON.stringify(items));
    window.location.href = "/checkout";
});