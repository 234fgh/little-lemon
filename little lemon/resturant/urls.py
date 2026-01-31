from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from reastaurant.views import MenuViewSet, BookingViewSet, index

# Create a router for Menu and Booking APIs
router = DefaultRouter()
router.register(r'menu', MenuViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),  # Home page
    path('api/', include(router.urls)),  # Menu and Booking APIs
    path('api-token-auth/', obtain_auth_token),  # Token auth
    # Djoser authentication endpoints
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]
