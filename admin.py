from django.contrib import admin
from .models import Order, StationeryOrder, PrintingOrder


class StationeryInline(admin.StackedInline):
    model = StationeryOrder
    extra = 0


class PrintingInline(admin.StackedInline):
    model = PrintingOrder
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_id", "customer_name", "order_date")
    inlines = [StationeryInline, PrintingInline]


@admin.register(StationeryOrder)
class StationeryAdmin(admin.ModelAdmin):
    list_display = ("product", "quantity", "total")


@admin.register(PrintingOrder)
class PrintingAdmin(admin.ModelAdmin):
    list_display = ("pages", "print_type", "total")