from django.shortcuts import render, redirect
from .models import Order
from collections import Counter
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST


# HOME
def home(request):
    return render(request, 'home.html')


# MENU
def menu(request):
    coffees = [
        {
    "name": "Latte",
    "price": 4,
    "image": "https://images.unsplash.com/photo-1511920170033-f8396924c348?auto=format&fit=crop&w=800&q=80"
},
        {
            "name": "Cappuccino",
            "price": 5,
            "image": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=800&q=80"
        },
        {
            "name": "Espresso",
            "price": 3,
            "image": "https://images.unsplash.com/photo-1510707577719-ae7c14805e3a?auto=format&fit=crop&w=800&q=80"
        },
   {
    "name": "Mocha",
    "price": 5,
    "image": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=800&q=80"
},
        {
            "name": "Americano",
            "price": 4,
            "image": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=800&q=80"
        },
        {
            "name": "Flat White",
            "price": 5,
            "image": "https://images.unsplash.com/photo-1509785307050-d4066910ec1e?auto=format&fit=crop&w=800&q=80"
        },    
        {
            "name": "Cold Brew",
            "price": 6,
            "image": "https://images.unsplash.com/photo-1511920170033-f8396924c348?auto=format&fit=crop&w=800&q=80"
        },
        {
            "name": "Iced Latte",
            "price": 6,
            "image": "https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&w=800&q=80"
        },
        {
            "name": "Caramel Macchiato",
            "price": 7,
            "image": "https://images.unsplash.com/photo-1498804103079-a6351b050096?auto=format&fit=crop&w=800&q=80"
        },
    ]

    return render(request, 'menu.html', {'coffees': coffees})


# ORDER
def order(request):
    success = False
    cart = request.session.get('cart', {})

    if request.method == "POST":
        name = request.POST.get('name')
        branch = request.POST.get('branch')

        if name:
            # 🔥 SAVE ALL CART ITEMS
            for item, qty in cart.items():
                Order.objects.create(
                    customer_name=name,
                    coffee_type=item,
                    quantity=qty,
                    branch=branch
                )

            # ✅ CLEAR CART AFTER ORDER
            request.session['cart'] = {}

            success = True

    return render(request, 'order.html', {
        'cart': request.session.get('cart', {}),
        'success': success
    })


# ADMIN
@login_required(login_url='/login/')
def admin_page(request):
    orders = Order.objects.all()

    total_orders = orders.count()
    total_quantity = sum(o.quantity for o in orders)

    coffee_list = [o.coffee_type for o in orders]
    most_ordered = Counter(coffee_list).most_common(1)
    most_ordered = most_ordered[0][0] if most_ordered else "None"

    # 🔥 NEW ANALYTICS
    branch_data = orders.values('branch').annotate(total=Sum('quantity'))
    coffee_data = orders.values('coffee_type').annotate(total=Sum('quantity'))

    context = {
        'orders': orders,
        'total_orders': total_orders,
        'total_quantity': total_quantity,
        'most_ordered': most_ordered,
        'branch_data': branch_data,
        'coffee_data': coffee_data,
    }

    return render(request, 'admin.html', context)
    


# DELETE ORDER (ADMIN)
@login_required(login_url='/login/')
def delete_order(request, id):
    order = Order.objects.get(id=id)
    order.delete()
    return redirect('/admin-page/')


# UPDATE ORDER STATUS
@require_POST
@login_required(login_url='/login/')
def update_status(request, id):
    order = Order.objects.get(id=id)
    new_status = request.POST.get('status')
    order.status = new_status
    order.save()
    return redirect('/admin-page/')


# LOGIN
def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('/admin-page/')

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('/')


# ADD TO CART
def add_to_cart(request):
    if request.method == "POST":
        coffee = request.POST.get('coffee')

        # ✅ GET EXISTING CART
        cart = request.session.get('cart', {})

        # FIX old list bug
        if isinstance(cart, list):
            cart = {}

        # ✅ ADD / UPDATE ITEM
        if coffee in cart:
            cart[coffee] += 1
        else:
            cart[coffee] = 1

        request.session['cart'] = cart

    return redirect('/cart/')


# VIEW CART
def view_cart(request):
    cart = request.session.get('cart', {})
    return render(request, 'cart.html', {'cart': cart})


# INCREASE
def increase_item(request, coffee):
    cart = request.session.get('cart', {})

    if coffee in cart:
        cart[coffee] += 1

    request.session['cart'] = cart
    return redirect('/cart/')


# DECREASE
def decrease_item(request, coffee):
    cart = request.session.get('cart', {})

    if coffee in cart:
        cart[coffee] -= 1

        if cart[coffee] <= 0:
            del cart[coffee]

    request.session['cart'] = cart
    return redirect('/cart/')