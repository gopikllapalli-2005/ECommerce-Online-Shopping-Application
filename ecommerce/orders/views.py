from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from cart.models import Cart, CartItem
from .models import Order, OrderItem


@login_required
def checkout(request):

    cart = Cart.objects.filter(user=request.user).first()

    if not cart:
        return redirect('view_cart')

    cart_items = CartItem.objects.filter(cart=cart)

    if not cart_items.exists():
        return redirect('view_cart')

    total_price = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    if request.method == "POST":

        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        pincode = request.POST.get('pincode')

        with transaction.atomic():

            order = Order.objects.create(
                user=request.user,
                total_amount=total_price,
                full_name=full_name,
                phone=phone,
                address=address,
                city=city,
                state=state,
                pincode=pincode
            )

            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )

            cart_items.delete()
            cart.delete()

        return render(request, 'orders/order_success.html', {
            'order': order
        })

    for item in cart_items:
        item.subtotal = item.product.price * item.quantity

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })
@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-order_date')

    return render(request, 'orders/my_orders.html', {
        'orders': orders
    })
     