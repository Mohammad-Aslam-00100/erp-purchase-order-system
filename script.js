const DEFAULT_API_BASE = "http://127.0.0.1:8000";

const apiBaseInput = document.getElementById("apiBaseInput");
const messageBox = document.getElementById("messageBox");

const vendorForm = document.getElementById("vendorForm");
const productForm = document.getElementById("productForm");
const poForm = document.getElementById("poForm");

const vendorsTableBody = document.getElementById("vendorsTableBody");
const productsTableBody = document.getElementById("productsTableBody");
const ordersTableBody = document.getElementById("ordersTableBody");

const vendorSelect = document.getElementById("po_vendor_id");
const productSelectionBox = document.getElementById("productSelectionBox");

function getApiBase() {
  const saved = localStorage.getItem("erp_api_base");
  const value = (apiBaseInput.value || saved || DEFAULT_API_BASE).trim().replace(/\/$/, "");
  return value || DEFAULT_API_BASE;
}

function setApiBase(value) {
  const cleanValue = (value || DEFAULT_API_BASE).trim().replace(/\/$/, "");
  localStorage.setItem("erp_api_base", cleanValue);
  apiBaseInput.value = cleanValue;
}

function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

function showMessage(message, type = "success") {
  messageBox.innerHTML = `<div class="alert ${type}">${message}</div>`;
}

function clearMessage() {
  messageBox.innerHTML = "";
}

function showSection(sectionId) {
  document.querySelectorAll(".section").forEach((section) => {
    section.classList.remove("active");
  });

  document.querySelectorAll(".tab-btn").forEach((button) => {
    button.classList.remove("active");
  });

  document.getElementById(sectionId).classList.add("active");
  document.querySelector(`[data-section="${sectionId}"]`).classList.add("active");
}

async function apiFetch(path, options = {}) {
  const url = `${getApiBase()}${path}`;

  try {
    const response = await fetch(url, options);
    const contentType = response.headers.get("content-type") || "";
    const isJson = contentType.includes("application/json");
    const data = isJson ? await response.json() : await response.text();

    if (!response.ok) {
      const message =
        typeof data === "object" && data !== null
          ? data.detail || data.error || JSON.stringify(data)
          : String(data);

      throw new Error(message || `HTTP ${response.status}`);
    }

    return data;
  } catch (error) {
    if (error instanceof TypeError) {
      throw new Error("Unable to connect to backend. Check server URL and CORS.");
    }
    throw error;
  }
}

async function testConnection() {
  try {
    const data = await apiFetch("/");
    showMessage(escapeHtml(data.message || "API is reachable"), "success");
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
}

async function loadVendors() {
  try {
    const vendors = await apiFetch("/vendors");

    vendorsTableBody.innerHTML = "";
    vendorSelect.innerHTML = `<option value="">Choose Vendor</option>`;

    vendors.forEach((vendor) => {
      vendorsTableBody.innerHTML += `
        <tr>
          <td>${escapeHtml(vendor.vendor_id)}</td>
          <td>${escapeHtml(vendor.vendor_name)}</td>
          <td>${escapeHtml(vendor.contact_email || "")}</td>
          <td>${escapeHtml(vendor.phone_number || "")}</td>
          <td>${escapeHtml(vendor.address || "")}</td>
        </tr>
      `;

      vendorSelect.innerHTML += `
        <option value="${escapeHtml(vendor.vendor_id)}">
          ${escapeHtml(vendor.vendor_name)}
        </option>
      `;
    });
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
}

async function loadProducts() {
  try {
    const products = await apiFetch("/products");

    productsTableBody.innerHTML = "";
    productSelectionBox.innerHTML = "";

    products.forEach((product) => {
      productsTableBody.innerHTML += `
        <tr>
          <td>${escapeHtml(product.product_id)}</td>
          <td>${escapeHtml(product.product_name)}</td>
          <td>${escapeHtml(product.sku)}</td>
          <td>${escapeHtml(product.unit_price)}</td>
          <td>${escapeHtml(product.stock_quantity)}</td>
        </tr>
      `;

      productSelectionBox.innerHTML += `
        <div class="product-item">
          <label class="checkbox-row">
            <input
              type="checkbox"
              class="product-check"
              value="${escapeHtml(product.product_id)}"
            />
            <span>
              ${escapeHtml(product.product_name)} (₹${escapeHtml(product.unit_price)})
            </span>
          </label>

          <input
            type="number"
            min="1"
            class="quantity-input"
            data-product-id="${escapeHtml(product.product_id)}"
            placeholder="Quantity"
          />
        </div>
      `;
    });
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
}

async function loadOrders() {
  try {
    const orders = await apiFetch("/purchase-orders");

    ordersTableBody.innerHTML = "";

    orders.forEach((order) => {
      ordersTableBody.innerHTML += `
        <tr>
          <td>${escapeHtml(order.po_id)}</td>
          <td>${escapeHtml(order.vendor_name)}</td>
          <td>${escapeHtml(order.order_date)}</td>
          <td>${escapeHtml(order.subtotal)}</td>
          <td>${escapeHtml(order.tax)}</td>
          <td>${escapeHtml(order.total_amount)}</td>
          <td>${escapeHtml(order.status)}</td>
        </tr>
      `;
    });
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
}

vendorForm.addEventListener("submit", async function (e) {
  e.preventDefault();
  clearMessage();

  const data = {
    vendor_name: document.getElementById("vendor_name").value.trim(),
    contact_email: document.getElementById("contact_email").value.trim() || null,
    phone_number: document.getElementById("phone_number").value.trim() || null,
    address: document.getElementById("address").value.trim() || null
  };

  try {
    const result = await apiFetch("/vendors", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(data)
    });

    showMessage(escapeHtml(result.message || "Vendor added successfully"), "success");
    vendorForm.reset();
    await loadVendors();
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
});

productForm.addEventListener("submit", async function (e) {
  e.preventDefault();
  clearMessage();

  const data = {
    product_name: document.getElementById("product_name").value.trim(),
    sku: document.getElementById("sku").value.trim(),
    unit_price: Number(document.getElementById("unit_price").value),
    stock_quantity: Number(document.getElementById("stock_quantity").value)
  };

  try {
    const result = await apiFetch("/products", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(data)
    });

    showMessage(escapeHtml(result.message || "Product added successfully"), "success");
    productForm.reset();
    await loadProducts();
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
});

poForm.addEventListener("submit", async function (e) {
  e.preventDefault();
  clearMessage();

  const vendorId = Number(vendorSelect.value);
  const checkedProducts = document.querySelectorAll(".product-check:checked");
  const items = [];

  checkedProducts.forEach((product) => {
    const productId = Number(product.value);
    const qtyInput = document.querySelector(`.quantity-input[data-product-id="${productId}"]`);
    const quantity = Number(qtyInput.value);

    if (quantity > 0) {
      items.push({
        product_id: productId,
        quantity: quantity
      });
    }
  });

  if (!vendorId) {
    showMessage("Please select a vendor", "error");
    return;
  }

  if (items.length === 0) {
    showMessage("Please select at least one product and enter quantity", "error");
    return;
  }

  try {
    const result = await apiFetch("/purchase-orders", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        vendor_id: vendorId,
        items
      })
    });

    showMessage(`Purchase order created successfully. PO ID: ${escapeHtml(result.po_id)}`, "success");
    poForm.reset();

    document.querySelectorAll(".product-check").forEach((checkbox) => {
      checkbox.checked = false;
    });

    document.querySelectorAll(".quantity-input").forEach((input) => {
      input.value = "";
    });

    await loadOrders();
  } catch (error) {
    showMessage(escapeHtml(error.message), "error");
  }
});

document.getElementById("saveApiBaseBtn").addEventListener("click", async () => {
  setApiBase(apiBaseInput.value);
  showMessage(`Saved API URL: ${escapeHtml(getApiBase())}`, "success");
  await testConnection();
});

document.getElementById("testConnectionBtn").addEventListener("click", testConnection);
document.getElementById("refreshVendorsBtn").addEventListener("click", loadVendors);
document.getElementById("refreshProductsBtn").addEventListener("click", loadProducts);
document.getElementById("refreshOrdersBtn").addEventListener("click", loadOrders);

document.querySelectorAll(".tab-btn").forEach((button) => {
  button.addEventListener("click", () => {
    showSection(button.dataset.section);
  });
});

async function initializePage() {
  const savedBase = localStorage.getItem("erp_api_base") || DEFAULT_API_BASE;
  setApiBase(savedBase);
  await testConnection();
  await loadVendors();
  await loadProducts();
  await loadOrders();
}

initializePage();