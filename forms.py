from datetime import time
from django import forms
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.utils import timezone
from .models import Booking, Order

phone_check = RegexValidator(r"^\+?\d{10,14}$", "Enter 10 to 14 digits, without spaces.")

class CheckoutForm(forms.ModelForm):
    phone = forms.CharField(max_length=15, validators=[phone_check])
    table_number = forms.IntegerField(required=False, min_value=1, max_value=50)
    class Meta:
        model = Order
        fields = ["name", "phone", "email", "takeaway", "table_number", "notes"]
    def clean(self):
        data = super().clean()
        if data.get("takeaway"):
            data["table_number"] = None
        elif not data.get("table_number") and "table_number" not in self.errors:
            self.add_error("table_number", "Enter your table number or choose takeaway.")
        return data

class BookingForm(forms.ModelForm):
    phone = forms.CharField(max_length=15, validators=[phone_check])
    guests = forms.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(20)])
    class Meta:
        model = Booking
        fields = ["name", "phone", "date", "time", "guests"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}), "time": forms.TimeInput(attrs={"type": "time"})}
    def clean(self):
        data = super().clean()
        day, at = data.get("date"), data.get("time")
        if day and at:
            now = timezone.localtime()
            if (day, at) <= (now.date(), now.time()):
                self.add_error("date", "Choose a future date and time.")
            if not time(11) <= at <= time(22):
                self.add_error("time", "We take bookings from 11:00 to 22:00.")
        return data
