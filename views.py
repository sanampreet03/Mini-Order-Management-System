from django.shortcuts import render
from .models import Order, StationeryOrder, PrintingOrder

PRODUCTS = {
    "Pen": 10,
    "Notebook": 50,
    "Stapler": 120,
    "Marker": 30
}


# -------------------------------
# Stationery Calculation
# -------------------------------
def calculate_stationery(product, quantity):
    unit_price = PRODUCTS[product]
    subtotal = unit_price * quantity

    discount = subtotal * 0.10 if quantity > 20 else 0
    total = subtotal - discount

    return unit_price, subtotal, discount, total


# -------------------------------
# Printing Calculation
# -------------------------------
def calculate_printing(pages, print_type, urgent):
    price_per_page = 5 if print_type == "bw" else 10
    subtotal = pages * price_per_page

    discount = subtotal * 0.10 if pages > 100 else 0
    urgency_fee = 50 if urgent else 0

    total = subtotal - discount + urgency_fee

    return price_per_page, subtotal, discount, urgency_fee, total


# -------------------------------
# Final Calculation
# -------------------------------
def calculate_final(stationery_total, printing_total):
    subtotal = stationery_total + printing_total
    tax = subtotal * 0.10
    delivery = 50
    grand_total = subtotal + tax + delivery

    return subtotal, tax, delivery, grand_total


# -------------------------------
# Main View
# -------------------------------
def order_view(request):
    if request.method == "POST":
        name = request.POST.get("name")

        product = request.POST.get("product")
        quantity = int(request.POST.get("quantity"))

        unit_price, s_subtotal, s_discount, s_total = calculate_stationery(product, quantity)

        pages = int(request.POST.get("pages"))
        print_type = request.POST.get("print_type")
        urgent = request.POST.get("urgent") == "on"

        price_per_page, p_subtotal, p_discount, urgency_fee, p_total = calculate_printing(
            pages, print_type, urgent
        )

        # -------- Final --------
        subtotal, tax, delivery, grand_total = calculate_final(s_total, p_total)

        # -------- Save Order --------
        order = Order.objects.create(customer_name=name)

        StationeryOrder.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            unit_price=unit_price,
            subtotal=s_subtotal,
            discount=s_discount,
            total=s_total
        )

        PrintingOrder.objects.create(
            order=order,
            pages=pages,
            print_type=print_type,
            price_per_page=price_per_page,
            subtotal=p_subtotal,
            discount=p_discount,
            urgency_fee=urgency_fee,
            total=p_total
        )

        # -------- Send to Template --------
        context = {
            "order": order,

            "stationery": {
                "product": product,
                "quantity": quantity,
                "unit_price": unit_price,
                "subtotal": s_subtotal,
                "discount": s_discount,
                "total": s_total
            },

            "printing": {
                "pages": pages,
                "type": print_type,
                "subtotal": p_subtotal,
                "discount": p_discount,
                "urgency_fee": urgency_fee,
                "total": p_total
            },

            "final": {
                "subtotal": subtotal,
                "tax": tax,
                "delivery": delivery,
                "grand_total": grand_total
            }
        }

        return render(request, "invoice.html", context)

    return render(request, "home.html")