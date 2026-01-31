Little Lemon Backend Capstone Project

API Endpoints to Test:

# Menu API
GET /api/menu/            → List all menu items
POST /api/menu/           → Create a new menu item
GET /api/menu/<id>/       → Get a single menu item
PUT /api/menu/<id>/       → Update a menu item
DELETE /api/menu/<id>/    → Delete a menu item

# Booking API
GET /api/bookings/         → List all bookings
POST /api/bookings/        → Create a new booking
GET /api/bookings/<id>/    → Get a single booking
PUT /api/bookings/<id>/    → Update a booking
DELETE /api/bookings/<id>/ → Delete a booking

# Authentication API (Djoser)
POST /auth/users/                  → Register a new user
POST /auth/token/login/            → Login to get token
POST /auth/token/logout/           → Logout user

# DRF Token Authentication
POST /api-token-auth/              → Get token for authentication

Notes:
- All POST, PUT, DELETE requests require authentication.
- Tested using the Insomnia REST Client.
