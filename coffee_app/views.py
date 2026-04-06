from django.shortcuts import render
from .models import Order
from django.shortcuts import redirect

def home(request):
    return render(request, 'home.html')

def menu(request):
    return render(request, 'menu.html')

def order(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        coffee = request.POST.get('coffee')
        quantity = request.POST.get('quantity')
        branch = request.POST.get('branch')

        Order.objects.create(
            customer_name=name,
            coffee_type=coffee,
            quantity=quantity,
            branch=branch
            
        )

        return render(request, 'home.html')

    return render(request, 'order.html')

def admin_page(request):
    orders = Order.objects.all()
    total_orders = Order.objects.count()
    total_quantity = sum([o.quantity for o in orders])

    coffee_types = [o.coffee_type for o in orders]
    most_common = None

    if coffee_types:
        most_common = max(set(coffee_types), key=coffee_types.count)

    return render(request, 'admin.html', {
        'orders': orders,
        'total_orders': total_orders,
        'total_quantity': total_quantity,
        'most_common': most_common
    })

def delete_order(request, id):
    order = Order.objects.get(id=id)
    order.delete()
    return redirect('/admin-page/')