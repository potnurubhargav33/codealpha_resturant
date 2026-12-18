from django.contrib import admin
from .models import Booking, Dish, Order, OrderItem

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "available", "popular"]
    list_editable = ["price", "available", "popular"]
    list_filter = ["category"]
    search_fields = ["name"]

class ItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["reference", "name", "total", "status", "created"]
    list_filter = ["status"]
    inlines = [ItemInline]

admin.site.register(Booking)
