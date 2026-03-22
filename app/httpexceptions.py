from fastapi import HTTPException, status

# 🔐 Auth & Users
def user_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found."
    )

def invalid_credentials():
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid username or password."
    )

def inactive_user():
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="User is inactive."
    )

def forbidden_action():
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="You are not allowed to perform this action."
    )

# 🛒 Products
def product_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found."
    )

def product_already_exists():
    raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail="Product already exists."
    )

def invalid_price():
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Invalid price value."
    )

# 🧺 Cart
def cart_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Cart not found."
    )

def cart_empty():
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Your cart is empty."
    )

def item_not_in_cart():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Item not found in cart."
    )

def invalid_quantity():
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Quantity must be greater than 0."
    )

# 📦 Orders / Checkout
def out_of_stock():
    raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail="Product is out of stock."
    )

def payment_failed():
    raise HTTPException(
        status_code=status.HTTP_402_PAYMENT_REQUIRED,
        detail="Payment failed."
    )

def order_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Order not found."
    )

# 📁 Uploads
def invalid_file_type():
    raise HTTPException(
        status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
        detail="Unsupported file type."
    )

def upload_failed():
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="File upload failed."
    )


def internal_error():
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Something went wrong."
    )

