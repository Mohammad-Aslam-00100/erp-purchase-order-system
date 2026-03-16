
# from fastapi import FastAPI
# from pydantic import BaseModel
# from sqlalchemy import create_engine, text

# app = FastAPI()

# DATABASE_URL = "postgresql+psycopg://postgres:kali@localhost:5432/erp_po_db"
# engine = create_engine(DATABASE_URL)


# class VendorCreate(BaseModel):
#     vendor_name: str
#     contact_email: str | None = None
#     phone_number: str | None = None
#     address: str | None = None


# @app.get("/")
# def home():
#     return {"message": "ERP Purchase Order API is running"}


# @app.get("/vendors")
# def get_vendors():
#     with engine.connect() as connection:
#         result = connection.execute(text("SELECT * FROM vendors"))
#         vendors = []
#         for row in result:
#             vendors.append({
#                 "vendor_id": row.vendor_id,
#                 "vendor_name": row.vendor_name,
#                 "contact_email": row.contact_email,
#                 "phone_number": row.phone_number,
#                 "address": row.address
#             })
#         return vendors


# @app.post("/vendors")
# def add_vendor(vendor: VendorCreate):
#     with engine.begin() as connection:
#         connection.execute(
#             text("""
#                 INSERT INTO vendors (vendor_name, contact_email, phone_number, address)
#                 VALUES (:vendor_name, :contact_email, :phone_number, :address)
#             """),
#             {
#                 "vendor_name": vendor.vendor_name,
#                 "contact_email": vendor.contact_email,
#                 "phone_number": vendor.phone_number,
#                 "address": vendor.address
#             }
#         )
#     return {"message": "Vendor added successfully"}



# class ProductCreate(BaseModel):
#     product_name: str
#     sku: str
#     unit_price: float
#     stock_quantity: int

# @app.post("/products")
# def add_product(product: ProductCreate):
#     with engine.begin() as connection:
#         connection.execute(
#             text("""
#                 INSERT INTO products (product_name, sku, unit_price, stock_quantity)
#                 VALUES (:product_name, :sku, :unit_price, :stock_quantity)
#             """),
#             {
#                 "product_name": product.product_name,
#                 "sku": product.sku,
#                 "unit_price": product.unit_price,
#                 "stock_quantity": product.stock_quantity
#             }
#         )
#     return {"message": "Product added successfully"}

# @app.get("/products")
# def get_products():
#     with engine.connect() as connection:
#         result = connection.execute(text("SELECT * FROM products"))
#         products = []
#         for row in result:
#             products.append({
#                 "product_id": row.product_id,
#                 "product_name": row.product_name,
#                 "sku": row.sku,
#                 "unit_price": float(row.unit_price),
#                 "stock_quantity": row.stock_quantity
#             })
#         return products
    

# class PurchaseOrderItemCreate(BaseModel):
#     product_id: int
#     quantity: int


# class PurchaseOrderCreate(BaseModel):
#     vendor_id: int
#     items: list[PurchaseOrderItemCreate]

# @app.post("/purchase-orders")
# def create_purchase_order(order: PurchaseOrderCreate):
#     with engine.begin() as connection:
#         # check vendor exists
#         vendor_result = connection.execute(
#             text("SELECT * FROM vendors WHERE vendor_id = :vendor_id"),
#             {"vendor_id": order.vendor_id}
#         ).fetchone()

#         if not vendor_result:
#             return {"error": "Vendor not found"}

#         subtotal = 0
#         order_items_data = []

#         for item in order.items:
#             product_result = connection.execute(
#                 text("SELECT * FROM products WHERE product_id = :product_id"),
#                 {"product_id": item.product_id}
#             ).fetchone()

#             if not product_result:
#                 return {"error": f"Product with id {item.product_id} not found"}

#             unit_price = float(product_result.unit_price)
#             line_total = unit_price * item.quantity
#             subtotal += line_total

#             order_items_data.append({
#                 "product_id": item.product_id,
#                 "quantity": item.quantity,
#                 "unit_price": unit_price,
#                 "line_total": line_total
#             })

#         tax = subtotal * 0.05
#         total_amount = subtotal + tax

#         po_result = connection.execute(
#             text("""
#                 INSERT INTO purchase_orders (vendor_id, subtotal, tax, total_amount, status)
#                 VALUES (:vendor_id, :subtotal, :tax, :total_amount, :status)
#                 RETURNING po_id
#             """),
#             {
#                 "vendor_id": order.vendor_id,
#                 "subtotal": subtotal,
#                 "tax": tax,
#                 "total_amount": total_amount,
#                 "status": "Created"
#             }
#         )

#         po_id = po_result.fetchone()[0]

#         for item in order_items_data:
#             connection.execute(
#                 text("""
#                     INSERT INTO purchase_order_items (po_id, product_id, quantity, unit_price, line_total)
#                     VALUES (:po_id, :product_id, :quantity, :unit_price, :line_total)
#                 """),
#                 {
#                     "po_id": po_id,
#                     "product_id": item["product_id"],
#                     "quantity": item["quantity"],
#                     "unit_price": item["unit_price"],
#                     "line_total": item["line_total"]
#                 }
#             )

#     return {
#         "message": "Purchase order created successfully",
#         "po_id": po_id,
#         "subtotal": subtotal,
#         "tax": tax,
#         "total_amount": total_amount
#     }

# class PurchaseOrderItemCreate(BaseModel):
#     product_id: int
#     quantity: int


# class PurchaseOrderCreate(BaseModel):
#     vendor_id: int
#     items: list[PurchaseOrderItemCreate]
# @app.post("/purchase-orders")
# def create_purchase_order(order: PurchaseOrderCreate):
#     with engine.begin() as connection:
#         # Check if vendor exists
#         vendor_result = connection.execute(
#             text("SELECT * FROM vendors WHERE vendor_id = :vendor_id"),
#             {"vendor_id": order.vendor_id}
#         ).fetchone()

#         if not vendor_result:
#             return {"error": "Vendor not found"}

#         if not order.items:
#             return {"error": "Items list cannot be empty"}

#         subtotal = 0
#         order_items_data = []

#         for item in order.items:
#             product_result = connection.execute(
#                 text("SELECT * FROM products WHERE product_id = :product_id"),
#                 {"product_id": item.product_id}
#             ).fetchone()

#             if not product_result:
#                 return {"error": f"Product with id {item.product_id} not found"}

#             unit_price = float(product_result.unit_price)
#             line_total = unit_price * item.quantity
#             subtotal += line_total

#             order_items_data.append({
#                 "product_id": item.product_id,
#                 "quantity": item.quantity,
#                 "unit_price": unit_price,
#                 "line_total": line_total
#             })

#         tax = subtotal * 0.05
#         total_amount = subtotal + tax

#         po_result = connection.execute(
#             text("""
#                 INSERT INTO purchase_orders (vendor_id, subtotal, tax, total_amount, status)
#                 VALUES (:vendor_id, :subtotal, :tax, :total_amount, :status)
#                 RETURNING po_id
#             """),
#             {
#                 "vendor_id": order.vendor_id,
#                 "subtotal": subtotal,
#                 "tax": tax,
#                 "total_amount": total_amount,
#                 "status": "Created"
#             }
#         )

#         po_id = po_result.fetchone()[0]

#         for item in order_items_data:
#             connection.execute(
#                 text("""
#                     INSERT INTO purchase_order_items (po_id, product_id, quantity, unit_price, line_total)
#                     VALUES (:po_id, :product_id, :quantity, :unit_price, :line_total)
#                 """),
#                 {
#                     "po_id": po_id,
#                     "product_id": item["product_id"],
#                     "quantity": item["quantity"],
#                     "unit_price": item["unit_price"],
#                     "line_total": item["line_total"]
#                 }
#             )

#     return {
#         "message": "Purchase order created successfully",
#         "po_id": po_id,
#         "subtotal": subtotal,
#         "tax": tax,
#         "total_amount": total_amount
#     }


# @app.get("/purchase-orders")
# def get_purchase_orders():
#     with engine.connect() as connection:
#         result = connection.execute(text("""
#             SELECT 
#                 po.po_id,
#                 v.vendor_name,
#                 po.order_date,
#                 po.subtotal,
#                 po.tax,
#                 po.total_amount,
#                 po.status
#             FROM purchase_orders po
#             JOIN vendors v ON po.vendor_id = v.vendor_id
#             ORDER BY po.po_id
#         """))

#         orders = []

#         for row in result:
#             orders.append({
#                 "po_id": row.po_id,
#                 "vendor_name": row.vendor_name,
#                 "order_date": str(row.order_date),
#                 "subtotal": float(row.subtotal),
#                 "tax": float(row.tax),
#                 "total_amount": float(row.total_amount),
#                 "status": row.status
#             })

#         return orders


# @app.get("/purchase-orders/{po_id}")
# def get_purchase_order(po_id: int):
#     with engine.connect() as connection:

#         order_result = connection.execute(
#             text("""
#                 SELECT 
#                     po.po_id,
#                     v.vendor_name,
#                     po.order_date,
#                     po.subtotal,
#                     po.tax,
#                     po.total_amount,
#                     po.status
#                 FROM purchase_orders po
#                 JOIN vendors v ON po.vendor_id = v.vendor_id
#                 WHERE po.po_id = :po_id
#             """),
#             {"po_id": po_id}
#         ).fetchone()

#         if not order_result:
#             return {"error": "Purchase order not found"}

#         items_result = connection.execute(
#             text("""
#                 SELECT 
#                     p.product_name,
#                     poi.quantity,
#                     poi.unit_price,
#                     poi.line_total
#                 FROM purchase_order_items poi
#                 JOIN products p ON poi.product_id = p.product_id
#                 WHERE poi.po_id = :po_id
#             """),
#             {"po_id": po_id}
#         )

#         items = []

#         for row in items_result:
#             items.append({
#                 "product_name": row.product_name,
#                 "quantity": row.quantity,
#                 "unit_price": float(row.unit_price),
#                 "line_total": float(row.line_total)
#             })

#         return {
#             "po_id": order_result.po_id,
#             "vendor_name": order_result.vendor_name,
#             "order_date": str(order_result.order_date),
#             "subtotal": float(order_result.subtotal),
#             "tax": float(order_result.tax),
#             "total_amount": float(order_result.total_amount),
#             "status": order_result.status,
#             "items": items
#         }


# from fastapi import FastAPI
# from pydantic import BaseModel, Field
# from sqlalchemy import create_engine, text
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()

# DATABASE_URL = "postgresql+psycopg://postgres:kali@localhost:5432/erp_po_db"
# engine = create_engine(DATABASE_URL)


# class VendorCreate(BaseModel):
#     vendor_name: str = Field(..., min_length=1)
#     contact_email: str | None = None
#     phone_number: str | None = None
#     address: str | None = None


# class ProductCreate(BaseModel):
#     product_name: str = Field(..., min_length=1)
#     sku: str = Field(..., min_length=1)
#     unit_price: float = Field(..., gt=0)
#     stock_quantity: int = Field(..., ge=0)


# class PurchaseOrderItemCreate(BaseModel):
#     product_id: int
#     quantity: int = Field(..., gt=0)


# class PurchaseOrderCreate(BaseModel):
#     vendor_id: int
#     items: list[PurchaseOrderItemCreate]


# @app.get("/")
# def home():
#     return {"message": "ERP Purchase Order API is running"}


# @app.get("/vendors")
# def get_vendors():
#     with engine.connect() as connection:
#         result = connection.execute(text("SELECT * FROM vendors ORDER BY vendor_id"))
#         vendors = []

#         for row in result:
#             vendors.append({
#                 "vendor_id": row.vendor_id,
#                 "vendor_name": row.vendor_name,
#                 "contact_email": row.contact_email,
#                 "phone_number": row.phone_number,
#                 "address": row.address
#             })

#         return vendors


# @app.post("/vendors")
# def add_vendor(vendor: VendorCreate):
#     with engine.begin() as connection:
#         connection.execute(
#             text("""
#                 INSERT INTO vendors (vendor_name, contact_email, phone_number, address)
#                 VALUES (:vendor_name, :contact_email, :phone_number, :address)
#             """),
#             {
#                 "vendor_name": vendor.vendor_name,
#                 "contact_email": vendor.contact_email,
#                 "phone_number": vendor.phone_number,
#                 "address": vendor.address
#             }
#         )

#     return {"message": "Vendor added successfully"}


# @app.get("/products")
# def get_products():
#     with engine.connect() as connection:
#         result = connection.execute(text("SELECT * FROM products ORDER BY product_id"))
#         products = []

#         for row in result:
#             products.append({
#                 "product_id": row.product_id,
#                 "product_name": row.product_name,
#                 "sku": row.sku,
#                 "unit_price": float(row.unit_price),
#                 "stock_quantity": row.stock_quantity
#             })

#         return products


# @app.post("/products")
# def add_product(product: ProductCreate):
#     try:
#         with engine.begin() as connection:
#             connection.execute(
#                 text("""
#                     INSERT INTO products (product_name, sku, unit_price, stock_quantity)
#                     VALUES (:product_name, :sku, :unit_price, :stock_quantity)
#                 """),
#                 {
#                     "product_name": product.product_name,
#                     "sku": product.sku,
#                     "unit_price": product.unit_price,
#                     "stock_quantity": product.stock_quantity
#                 }
#             )

#         return {"message": "Product added successfully"}

#     except Exception as e:
#         return {"error": str(e)}


# @app.post("/purchase-orders")
# def create_purchase_order(order: PurchaseOrderCreate):
#     with engine.begin() as connection:
#         vendor_result = connection.execute(
#             text("SELECT * FROM vendors WHERE vendor_id = :vendor_id"),
#             {"vendor_id": order.vendor_id}
#         ).fetchone()

#         if not vendor_result:
#             return {"error": "Vendor not found"}

#         if not order.items:
#             return {"error": "Items list cannot be empty"}

#         subtotal = 0
#         order_items_data = []

#         for item in order.items:
#             product_result = connection.execute(
#                 text("SELECT * FROM products WHERE product_id = :product_id"),
#                 {"product_id": item.product_id}
#             ).fetchone()

#             if not product_result:
#                 return {"error": f"Product with id {item.product_id} not found"}

#             unit_price = float(product_result.unit_price)
#             line_total = unit_price * item.quantity
#             subtotal += line_total

#             order_items_data.append({
#                 "product_id": item.product_id,
#                 "quantity": item.quantity,
#                 "unit_price": unit_price,
#                 "line_total": line_total
#             })

#         tax = subtotal * 0.05
#         total_amount = subtotal + tax

#         po_result = connection.execute(
#             text("""
#                 INSERT INTO purchase_orders (vendor_id, subtotal, tax, total_amount, status)
#                 VALUES (:vendor_id, :subtotal, :tax, :total_amount, :status)
#                 RETURNING po_id
#             """),
#             {
#                 "vendor_id": order.vendor_id,
#                 "subtotal": subtotal,
#                 "tax": tax,
#                 "total_amount": total_amount,
#                 "status": "Created"
#             }
#         )

#         po_id = po_result.fetchone()[0]

#         for item in order_items_data:
#             connection.execute(
#                 text("""
#                     INSERT INTO purchase_order_items (po_id, product_id, quantity, unit_price, line_total)
#                     VALUES (:po_id, :product_id, :quantity, :unit_price, :line_total)
#                 """),
#                 {
#                     "po_id": po_id,
#                     "product_id": item["product_id"],
#                     "quantity": item["quantity"],
#                     "unit_price": item["unit_price"],
#                     "line_total": item["line_total"]
#                 }
#             )

#     return {
#         "message": "Purchase order created successfully",
#         "po_id": po_id,
#         "subtotal": subtotal,
#         "tax": tax,
#         "total_amount": total_amount
#     }


# @app.get("/purchase-orders")
# def get_purchase_orders():
#     with engine.connect() as connection:
#         result = connection.execute(text("""
#             SELECT 
#                 po.po_id,
#                 v.vendor_name,
#                 po.order_date,
#                 po.subtotal,
#                 po.tax,
#                 po.total_amount,
#                 po.status
#             FROM purchase_orders po
#             JOIN vendors v ON po.vendor_id = v.vendor_id
#             ORDER BY po.po_id
#         """))

#         orders = []

#         for row in result:
#             orders.append({
#                 "po_id": row.po_id,
#                 "vendor_name": row.vendor_name,
#                 "order_date": str(row.order_date),
#                 "subtotal": float(row.subtotal),
#                 "tax": float(row.tax),
#                 "total_amount": float(row.total_amount),
#                 "status": row.status
#             })

#         return orders


# @app.get("/purchase-orders/{po_id}")
# def get_purchase_order(po_id: int):
#     with engine.connect() as connection:
#         order_result = connection.execute(
#             text("""
#                 SELECT 
#                     po.po_id,
#                     v.vendor_name,
#                     po.order_date,
#                     po.subtotal,
#                     po.tax,
#                     po.total_amount,
#                     po.status
#                 FROM purchase_orders po
#                 JOIN vendors v ON po.vendor_id = v.vendor_id
#                 WHERE po.po_id = :po_id
#             """),
#             {"po_id": po_id}
#         ).fetchone()

#         if not order_result:
#             return {"error": "Purchase order not found"}

#         items_result = connection.execute(
#             text("""
#                 SELECT 
#                     p.product_name,
#                     poi.quantity,
#                     poi.unit_price,
#                     poi.line_total
#                 FROM purchase_order_items poi
#                 JOIN products p ON poi.product_id = p.product_id
#                 WHERE poi.po_id = :po_id
#             """),
#             {"po_id": po_id}
#         )

#         items = []

#         for row in items_result:
#             items.append({
#                 "product_name": row.product_name,
#                 "quantity": row.quantity,
#                 "unit_price": float(row.unit_price),
#                 "line_total": float(row.line_total)
#             })

#         return {
#             "po_id": order_result.po_id,
#             "vendor_name": order_result.vendor_name,
#             "order_date": str(order_result.order_date),
#             "subtotal": float(order_result.subtotal),
#             "tax": float(order_result.tax),
#             "total_amount": float(order_result.total_amount),
#             "status": order_result.status,
#             "items": items
#         }




#-------------------------------------final code -------------------

from fastapi import FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, text
from fastapi.middleware.cors import CORSMiddleware

# Initialize FastAPI
app = FastAPI()

# Enable CORS so frontend can communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database connection
DATABASE_URL = "postgresql+psycopg://postgres:kali@localhost:5432/erp_po_db"
engine = create_engine(DATABASE_URL)

# ---------------------------
# Models
# ---------------------------

class VendorCreate(BaseModel):
    vendor_name: str = Field(..., min_length=1)
    contact_email: str | None = None
    phone_number: str | None = None
    address: str | None = None


class ProductCreate(BaseModel):
    product_name: str = Field(..., min_length=1)
    sku: str = Field(..., min_length=1)
    unit_price: float = Field(..., gt=0)
    stock_quantity: int = Field(..., ge=0)


class PurchaseOrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class PurchaseOrderCreate(BaseModel):
    vendor_id: int
    items: list[PurchaseOrderItemCreate]


# ---------------------------
# Root API
# ---------------------------

@app.get("/")
def home():
    return {"message": "ERP Purchase Order API is running"}


# ---------------------------
# Vendor APIs
# ---------------------------

@app.get("/vendors")
def get_vendors():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM vendors ORDER BY vendor_id"))

        vendors = []
        for row in result:
            vendors.append({
                "vendor_id": row.vendor_id,
                "vendor_name": row.vendor_name,
                "contact_email": row.contact_email,
                "phone_number": row.phone_number,
                "address": row.address
            })

        return vendors


@app.post("/vendors")
def add_vendor(vendor: VendorCreate):
    with engine.begin() as connection:
        connection.execute(
            text("""
                INSERT INTO vendors (vendor_name, contact_email, phone_number, address)
                VALUES (:vendor_name, :contact_email, :phone_number, :address)
            """),
            {
                "vendor_name": vendor.vendor_name,
                "contact_email": vendor.contact_email,
                "phone_number": vendor.phone_number,
                "address": vendor.address
            }
        )

    return {"message": "Vendor added successfully"}


# ---------------------------
# Product APIs
# ---------------------------

@app.get("/products")
def get_products():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM products ORDER BY product_id"))

        products = []
        for row in result:
            products.append({
                "product_id": row.product_id,
                "product_name": row.product_name,
                "sku": row.sku,
                "unit_price": float(row.unit_price),
                "stock_quantity": row.stock_quantity
            })

        return products


@app.post("/products")
def add_product(product: ProductCreate):
    try:
        with engine.begin() as connection:
            connection.execute(
                text("""
                    INSERT INTO products (product_name, sku, unit_price, stock_quantity)
                    VALUES (:product_name, :sku, :unit_price, :stock_quantity)
                """),
                {
                    "product_name": product.product_name,
                    "sku": product.sku,
                    "unit_price": product.unit_price,
                    "stock_quantity": product.stock_quantity
                }
            )

        return {"message": "Product added successfully"}

    except Exception as e:
        return {"error": str(e)}


# ---------------------------
# Create Purchase Order
# ---------------------------

@app.post("/purchase-orders")
def create_purchase_order(order: PurchaseOrderCreate):

    with engine.begin() as connection:

        # Check vendor
        vendor = connection.execute(
            text("SELECT * FROM vendors WHERE vendor_id = :vendor_id"),
            {"vendor_id": order.vendor_id}
        ).fetchone()

        if not vendor:
            return {"error": "Vendor not found"}

        if not order.items:
            return {"error": "Items list cannot be empty"}

        subtotal = 0
        order_items = []

        for item in order.items:

            product = connection.execute(
                text("SELECT * FROM products WHERE product_id = :product_id"),
                {"product_id": item.product_id}
            ).fetchone()

            if not product:
                return {"error": f"Product with id {item.product_id} not found"}

            unit_price = float(product.unit_price)
            line_total = unit_price * item.quantity
            subtotal += line_total

            order_items.append({
                "product_id": item.product_id,
                "quantity": item.quantity,
                "unit_price": unit_price,
                "line_total": line_total
            })

        tax = subtotal * 0.05
        total_amount = subtotal + tax

        po_result = connection.execute(
            text("""
                INSERT INTO purchase_orders (vendor_id, subtotal, tax, total_amount, status)
                VALUES (:vendor_id, :subtotal, :tax, :total_amount, 'Created')
                RETURNING po_id
            """),
            {
                "vendor_id": order.vendor_id,
                "subtotal": subtotal,
                "tax": tax,
                "total_amount": total_amount
            }
        )

        po_id = po_result.fetchone()[0]

        for item in order_items:
            connection.execute(
                text("""
                    INSERT INTO purchase_order_items
                    (po_id, product_id, quantity, unit_price, line_total)
                    VALUES (:po_id, :product_id, :quantity, :unit_price, :line_total)
                """),
                {
                    "po_id": po_id,
                    "product_id": item["product_id"],
                    "quantity": item["quantity"],
                    "unit_price": item["unit_price"],
                    "line_total": item["line_total"]
                }
            )

    return {
        "message": "Purchase order created successfully",
        "po_id": po_id,
        "subtotal": subtotal,
        "tax": tax,
        "total_amount": total_amount
    }


# ---------------------------
# Get All Purchase Orders
# ---------------------------

@app.get("/purchase-orders")
def get_purchase_orders():

    with engine.connect() as connection:

        result = connection.execute(text("""
            SELECT
                po.po_id,
                v.vendor_name,
                po.order_date,
                po.subtotal,
                po.tax,
                po.total_amount,
                po.status
            FROM purchase_orders po
            JOIN vendors v ON po.vendor_id = v.vendor_id
            ORDER BY po.po_id
        """))

        orders = []

        for row in result:
            orders.append({
                "po_id": row.po_id,
                "vendor_name": row.vendor_name,
                "order_date": str(row.order_date),
                "subtotal": float(row.subtotal),
                "tax": float(row.tax),
                "total_amount": float(row.total_amount),
                "status": row.status
            })

        return orders


# ---------------------------
# Get One Purchase Order
# ---------------------------

@app.get("/purchase-orders/{po_id}")
def get_purchase_order(po_id: int):

    with engine.connect() as connection:

        order = connection.execute(
            text("""
                SELECT
                    po.po_id,
                    v.vendor_name,
                    po.order_date,
                    po.subtotal,
                    po.tax,
                    po.total_amount,
                    po.status
                FROM purchase_orders po
                JOIN vendors v ON po.vendor_id = v.vendor_id
                WHERE po.po_id = :po_id
            """),
            {"po_id": po_id}
        ).fetchone()

        if not order:
            return {"error": "Purchase order not found"}

        items_result = connection.execute(
            text("""
                SELECT
                    p.product_name,
                    poi.quantity,
                    poi.unit_price,
                    poi.line_total
                FROM purchase_order_items poi
                JOIN products p ON poi.product_id = p.product_id
                WHERE poi.po_id = :po_id
            """),
            {"po_id": po_id}
        )

        items = []

        for row in items_result:
            items.append({
                "product_name": row.product_name,
                "quantity": row.quantity,
                "unit_price": float(row.unit_price),
                "line_total": float(row.line_total)
            })

        return {
            "po_id": order.po_id,
            "vendor_name": order.vendor_name,
            "order_date": str(order.order_date),
            "subtotal": float(order.subtotal),
            "tax": float(order.tax),
            "total_amount": float(order.total_amount),
            "status": order.status,
            "items": items
        }