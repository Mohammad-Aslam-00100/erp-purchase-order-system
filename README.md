# ERP Purchase Order Management System

## Overview

This project is a simple **ERP-style Purchase Order Management System** developed using **FastAPI**, **PostgreSQL**, and **HTML/CSS/JavaScript**.

The system allows users to manage vendors, manage products, create purchase orders, and view purchase order details.
It demonstrates backend API development, database integration, and frontend interaction with REST APIs.

---

# Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic

### Frontend

* HTML
* CSS
* JavaScript
* Bootstrap

---

# Project Structure

```
Assginement_ERP_MRP module/
│
├── main.py              # FastAPI backend
├── index.html           # Frontend interface
├── style.css            # UI styling
├── script.js            # Frontend logic
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── .gitignore
└── venv/ or myenv/      # Virtual environment
```

---

# Features

* Vendor Management
* Product Management
* Purchase Order Creation
* Purchase Order Listing
* Tax calculation (5%)
* ERP-style frontend dashboard
* REST API backend

---

# Database Setup

Create the PostgreSQL database:

```sql
CREATE DATABASE erp_po_db;
```

Create the following tables:

### Vendors Table

```sql
CREATE TABLE vendors (
    vendor_id SERIAL PRIMARY KEY,
    vendor_name VARCHAR(255) NOT NULL,
    contact_email VARCHAR(255),
    phone_number VARCHAR(50),
    address TEXT
);
```

### Products Table

```sql
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    sku VARCHAR(100) UNIQUE NOT NULL,
    unit_price NUMERIC(10,2) NOT NULL,
    stock_quantity INTEGER DEFAULT 0
);
```

### Purchase Orders Table

```sql
CREATE TABLE purchase_orders (
    po_id SERIAL PRIMARY KEY,
    vendor_id INTEGER REFERENCES vendors(vendor_id),
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    subtotal NUMERIC(10,2),
    tax NUMERIC(10,2),
    total_amount NUMERIC(10,2),
    status VARCHAR(50)
);
```

### Purchase Order Items Table

```sql
CREATE TABLE purchase_order_items (
    item_id SERIAL PRIMARY KEY,
    po_id INTEGER REFERENCES purchase_orders(po_id),
    product_id INTEGER REFERENCES products(product_id),
    quantity INTEGER,
    unit_price NUMERIC(10,2),
    line_total NUMERIC(10,2)
);
```

---

# Install Dependencies

Activate virtual environment:

Windows:

```
venv\Scripts\activate
```

Install required packages:

```
pip install -r requirements.txt
```

---

# Run Backend Server

Start the FastAPI server:

```
uvicorn main:app --reload
```

Open API documentation:

```
http://127.0.0.1:8000/docs
```

---

# Run Frontend

Open:

```
index.html
```

in your browser or using **VS Code Live Server**.

In the frontend API settings, set:

```
http://127.0.0.1:8000
```

---
## Screenshots

### Vendors Page
![Vendors Page](screenshots/vendors.png)

### Products Page
![Products Page](screenshots/products.png)

### Create Purchase Order Page
![Create Purchase Order Page](screenshots/create-po.png)

### Orders Page
![Orders Page](screenshots/orders.png)

### Swagger API Documentation
![Swagger API Documentation](screenshots/swagger.jpeg)


# API Endpoints

| Method | Endpoint              | Description                      |
| ------ | --------------------- | -------------------------------- |
| GET    | /                     | Test API                         |
| GET    | /vendors              | Retrieve all vendors             |
| POST   | /vendors              | Add new vendor                   |
| GET    | /products             | Retrieve all products            |
| POST   | /products             | Add new product                  |
| POST   | /purchase-orders      | Create purchase order            |
| GET    | /purchase-orders      | Retrieve all purchase orders     |
| GET    | /purchase-orders/{id} | Retrieve specific purchase order |

---

# Application Workflow

1. Add vendors
2. Add products
3. Create purchase order
4. View purchase order list

Purchase order totals are automatically calculated with tax.

---

# Author

**Mohammad Aslam**
B.Tech Computer Science Engineering

---
