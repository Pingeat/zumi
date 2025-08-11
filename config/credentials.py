# config/credentials.py

# WhatsApp API credentials
META_ACCESS_TOKEN = "EAAXmE6N0zpwBPNBIB4BaZBJk4cAWAqLDeUIW2gtBqC6WlsHBlucZCHJEqaGEXgdneY7pJxImAYXZCZBP6dGrXlWZBoKi3qdGYX2SKAc18JvbM5ViD9lrsVvrvNBx39RYu7adrvQHdiE6StJrNb5nNSsb0W04UlLjInzrJfprkJ8HDd7nqKTyLfQ3HsAoZAKMLq"
META_PHONE_NUMBER_ID = "700017766525097"
WHATSAPP_API_URL = "https://graph.facebook.com/v23.0/700017766525097/messages"
WHATSAPP_CATALOG_ID = "1225552106016549"  # Optional, if using WhatsApp Catalog

# Verification token for webhook
META_VERIFY_TOKEN = "Pingeat@123"

# Redis connection
REDIS_URL = "redis://localhost:6379/0"

# Razorpay credentials
RAZORPAY_KEY_ID = "rzp_live_jtGMQ5k5QGHxFg"
RAZORPAY_KEY_SECRET = "FEMHAO4zeUFnAiKZPLe44NRN"

GOOGLE_MAPS_API_KEY = "AIzaSyCuUz9N78WZAT1N38ffIDkbySI3_0zkZgE"

# CSV file paths (relative to project root)
ORDERS_CSV = "../data/orders.csv"
CART_REMINDERS_CSV = "../data/cart_reminders.csv"
USER_ACTIVITY_LOG_CSV = "../data/user_activity_log.csv"
BRANCHES_CSV = "../data/branches.csv"
BRANDS_CSV = "../data/brands.csv"
