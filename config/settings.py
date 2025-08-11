# config/settings.py

# Brand configuration
BRAND_NAME = "Zumi"
GREETING_MESSAGE = "🌿 *Welcome to Zumi*\n\n" \
                  "Your one-stop shop for guilt-free products!\n\n" \
                  "How can we help you today?"

# Branch contacts (for order notifications)
BRANCH_CONTACTS = {
    "Kondapur": ["916302588275"],
    "Madhapur": ["917075442898"],
    "Manikonda": ["919392016847"],
    "Nizampet": ["916303241076"],
    "Nanakramguda": ["916303237242"],
    "Madhapur": ["919640112005"],
    "West Maredpally": ["919032366276"]
}

OTHER_NUMBERS = ["919640112005", "918074301029"]

# Branch coordinates (latitude, longitude)
BRANCH_COORDINATES = {
    "Kondapur": (17.4354, 78.3775),
    "Madhapur": (17.4409, 78.3490),
    "Manikonda": (17.4578, 78.3701),
    "Nizampet": (17.5152, 78.3385),
    "Nanakramguda": (17.4632, 78.3813),
    "Madhapur": (17.453257381591207, 78.39550445225969),
    "West Maredpally": (17.4558529177458, 78.50727064061495)
}

# Delivery radius in kilometers
DELIVERY_RADIUS_KM = 6.0

# Cart reminder settings
CART_REMINDER_INTERVAL_HOURS = 2
DAILY_REMINDER_TIME = "10:00"  # 10 AM

# Order status
ORDER_STATUS = {
    "PENDING": "Pending",
    "PAID": "Paid",
    "READY": "Ready",
    "ON_THE_WAY": "On The Way",
    "DELIVERED": "Delivered",
    "CANCELLED": "Cancelled"
}

# Order status progression
ORDER_STATUS = {
    "PENDING": "Pending",
    "PAID": "Paid",
    "READY": "Ready",
    "ON_THE_WAY": "On The Way",
    "DELIVERED": "Delivered",
    "CANCELLED": "Cancelled"
}

# Payment methods
PAYMENT_METHODS = ["Pay Now", "Cash on Delivery"]

# WhatsApp Catalog product ID to name mapping
# WhatsApp Catalog product ID to name mapping
PRODUCT_CATALOG = {
    "w4w37b2azl": {"name": "Milkshake", "price": 100},
    "t0xsjnaunp": {"name": "Rasmalai Milkshake", "price": 60},
    "ft1y7tr0ly": {"name": "Kheer Milkshake", "price": 60},
    "4aa8se1b5w": {"name": "Chocolate Milkshake", "price": 60},
    "95uqsrewl9": {"name": "Filter Kaapi", "price": 60}
}


# Bulk order contact information
BULK_ORDER_CONTACT = {
    "phone": "919876543210",
    "email": "bulk@kanukaorganics.com"
}


ADMIN_NUMBERS = ["918074301029","919640112005"]

# Current active brand (can be changed dynamically)
# ACTIVE_BRAND = "default"

# def get_brand_config(brand_name=None):
#     """Get configuration for a specific brand or the active brand"""
#     if brand_name is None:
#         brand_name = ACTIVE_BRAND
    
#     if brand_name in BRAND_CONFIG:
#         return BRAND_CONFIG[brand_name]
    
#     # Return default if brand not found
#     return BRAND_CONFIG["default"]

# def set_active_brand(brand_name):
#     """Set the active brand"""
#     global ACTIVE_BRAND
#     if brand_name in BRAND_CONFIG:
#         ACTIVE_BRAND = brand_name
#         return True
#     return False