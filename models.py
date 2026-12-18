import uuid
from django.db import models

def new_ref():
    return uuid.uuid4().hex[:12].upper()

class Dish(models.Model):
    CATEGORIES = [(c, c) for c in ("Starters", "Main Course", "Desserts", "Beverages")]
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    description = models.CharField(max_length=250)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to="dishes/", blank=True)
    available = models.BooleanField(default=True)
    popular = models.BooleanField(default=False)
    def __str__(self):
        return self.name

class Order(models.Model):
    STATUSES = [(s, s) for s in ("Pending", "Preparing", "Ready", "Completed", "Cancelled")]
    reference = models.CharField(max_length=12, unique=True, default=new_ref, editable=False)
    name = models.CharField(max_length=80)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    takeaway = models.BooleanField(default=False)
    table_number = models.PositiveSmallIntegerField(null=True, blank=True)
    notes = models.CharField(max_length=300, blank=True)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=12, choices=STATUSES, default="Pending")
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.reference

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    dish = models.ForeignKey(Dish, on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveSmallIntegerField()

class Booking(models.Model):
    name = models.CharField(max_length=80)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    guests = models.PositiveSmallIntegerField()
    created = models.DateTimeField(auto_now_add=True)
