from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from shop import views as v
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", v.home, name="home"),
    path("menu/", v.menu, name="menu"),
    path("cart/", v.cart, name="cart"),
    path("cart/<int:pk>/", v.cart_update, name="cart_update"),
    path("checkout/", v.checkout, name="checkout"),
    path("order/<str:ref>/", v.order_done, name="order_done"),
    path("book/", v.book, name="book"),
    path("dashboard/", v.dashboard, name="dashboard"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
