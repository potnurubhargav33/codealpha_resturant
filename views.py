from decimal import Decimal, ROUND_HALF_UP
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import BookingForm, CheckoutForm
from .models import Booking, Dish, Order, OrderItem

TAX_RATE = Decimal("0.05")

def cart_lines(request):
    """Prices always come from the database, never from the browser."""
    saved = request.session.get("cart", {})
    lines = [{"dish": d, "qty": saved[str(d.pk)], "amount": d.price * saved[str(d.pk)]}
             for d in Dish.objects.filter(pk__in=saved.keys(), available=True)]
    subtotal = sum((l["amount"] for l in lines), Decimal("0"))
    tax = (subtotal * TAX_RATE).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return {"lines": lines, "subtotal": subtotal, "tax": tax, "total": subtotal + tax}

def home(request):
    return render(request, "shop/home.html", {"popular": Dish.objects.filter(popular=True, available=True)[:6]})

def menu(request):
    q, category = request.GET.get("q", "").strip(), request.GET.get("category", "")
    dishes = Dish.objects.order_by("category", "name")
    if q:
        dishes = dishes.filter(name__icontains=q)
    if category:
        dishes = dishes.filter(category=category)
    return render(request, "shop/menu.html", {"dishes": dishes, "q": q, "category": category, "categories": [c for c, _ in Dish.CATEGORIES]})

def cart(request):
    return render(request, "shop/cart.html", cart_lines(request))

@require_POST
def cart_update(request, pk):
    saved = request.session.get("cart", {})
    key, action = str(pk), request.POST.get("action")
    qty = saved.get(key, 0)
    if action == "add":
        get_object_or_404(Dish, pk=pk, available=True)
        qty = min(qty + 1, 20)
        messages.success(request, "Added to your cart.")
    elif action == "less":
        qty -= 1
    elif action == "remove":
        qty = 0
    if qty > 0:
        saved[key] = qty
    else:
        saved.pop(key, None)
    request.session["cart"] = saved
    return redirect("menu" if request.POST.get("from") == "menu" else "cart")

def checkout(request):
    data = cart_lines(request)
    if not data["lines"]:
        messages.error(request, "Your cart is empty. Add a dish first.")
        return redirect("menu")
    form = CheckoutForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            order = form.save(commit=False)
            order.subtotal, order.tax, order.total = data["subtotal"], data["tax"], data["total"]
            order.save()
            OrderItem.objects.bulk_create([OrderItem(order=order, dish=l["dish"], price=l["dish"].price, quantity=l["qty"]) for l in data["lines"]])
        request.session["cart"] = {}
        return redirect("order_done", ref=order.reference)
    return render(request, "shop/form.html", {**data, "form": form, "title": "Checkout", "button": "Place order"})

def order_done(request, ref):
    return render(request, "shop/done.html", {"order": get_object_or_404(Order, reference=ref)})

def book(request):
    form = BookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your table request is saved.")
        return redirect("book")
    return render(request, "shop/form.html", {"form": form, "title": "Book a table", "button": "Book table"})

@staff_member_required
def dashboard(request):
    if request.method == "POST":
        order = get_object_or_404(Order, pk=request.POST.get("order"))
        status = request.POST.get("status")
        if status in dict(Order.STATUSES):
            order.status = status
            order.save(update_fields=["status"])
        return redirect("dashboard")
    today = timezone.localdate()
    todays = Order.objects.filter(created__date=today).exclude(status="Cancelled")
    return render(request, "shop/dashboard.html", {
        "count": todays.count(), "revenue": todays.aggregate(s=Sum("total"))["s"] or 0,
        "orders": Order.objects.order_by("-created").prefetch_related("items__dish")[:30],
        "bookings": Booking.objects.filter(date__gte=today).order_by("date", "time"),
        "statuses": [s for s, _ in Order.STATUSES]})
