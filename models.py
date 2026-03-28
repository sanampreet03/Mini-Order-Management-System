from django.db import models
import uuid
from order import views

class Order(models.Model):
    order_id = models.CharField(max_length=10, unique=True, editable=False)
    customer_name = models.CharField(max_length=100)
    order_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.order_id:
            self.order_id = str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order_id} - {self.customer_name}"


class StationeryOrder(models.Model):
    PRODUCT_CHOICES = [
        ("Pen", "Pen"),
        ("Notebook", "Notebook"),
        ("Stapler", "Stapler"),
        ("Marker", "Marker"),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    product = models.CharField(max_length=20, choices=PRODUCT_CHOICES)
    quantity = models.IntegerField()
    unit_price = models.FloatField()
    subtotal = models.FloatField()
    discount = models.FloatField()
    total = models.FloatField()

    def __str__(self):
        return f"{self.product} ({self.quantity})"


class PrintingOrder(models.Model):
    PRINT_TYPE_CHOICES = [
        ("bw", "Black & White"),
        ("color", "Color"),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    pages = models.IntegerField()
    print_type = models.CharField(max_length=10, choices=PRINT_TYPE_CHOICES)
    price_per_page = models.FloatField()
    subtotal = models.FloatField()
    discount = models.FloatField()
    urgency_fee = models.FloatField()
    total = models.FloatField()

    def __str__(self):
        return f"{self.pages} pages ({self.print_type})"

