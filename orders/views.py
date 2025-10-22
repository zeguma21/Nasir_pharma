from django.shortcuts import render, redirect, get_object_or_404
from .models import Order
from .forms import OrderForm
from customers.models import Customer

# -------------------------
# Create Order
# -------------------------
def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)

            # Manual customer name from form
            customer_name = request.POST.get('customer_name')
            if customer_name:
                # Generate dummy unique email for new customer
                dummy_email = f"{customer_name.replace(' ', '_')}_{Customer.objects.count()+1}@example.com"
                customer, created = Customer.objects.get_or_create(
                    name=customer_name,
                    defaults={'email': dummy_email}
                )
                order.customer = customer  # Assign customer to order
            else:
                form.add_error('customer_name', 'Customer name is required.')
                return render(request, 'orders/create_order.html', {'form': form})

            order.save()
            return redirect('order_list')
    else:
        form = OrderForm()

    return render(request, 'orders/create_order.html', {'form': form})


# -------------------------
# Edit Order
# -------------------------
def edit_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            order = form.save(commit=False)
            customer_name = request.POST.get('customer_name')
            if customer_name:
                dummy_email = f"{customer_name.replace(' ', '_')}_{Customer.objects.count()+1}@example.com"
                customer, created = Customer.objects.get_or_create(
                    name=customer_name,
                    defaults={'email': dummy_email}
                )
                order.customer = customer
            else:
                form.add_error('customer_name', 'Customer name is required.')
                return render(request, 'orders/create_order.html', {'form': form, 'title': 'Edit Order'})

            order.save()
            return redirect('order_list')
    else:
        form = OrderForm(instance=order)
        # Prefill customer_name in form
        if order.customer:
            form.fields['customer_name'].initial = order.customer.name

    return render(request, 'orders/create_order.html', {'form': form, 'title': 'Edit Order'})


# -------------------------
# Delete Order
# -------------------------
def delete_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('order_list')
    return render(request, 'orders/order_confirm_delete.html', {'order': order})


# -------------------------
# List Orders
# -------------------------
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})
