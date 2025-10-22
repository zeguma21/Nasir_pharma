# ==========================
# Imports
# ==========================
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model
from .forms import UserForm, CustomUserForm
from .models import CustomUser
from orders.models import Order

User = get_user_model()

# ==========================
# Login view
# ==========================
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            # Redirect based on user type
            if user.is_staff:  # Admin
                return redirect('admin_dashboard')
            else:  # Normal user
                return redirect('user_dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'accounts/login.html')


# ==========================
# Redirect based on login
# ==========================
@login_required
def home_redirect(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
    else:
        return redirect('user_dashboard')


# ==========================
# Admin dashboard
# ==========================
@login_required
@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    total_users = User.objects.count()
    total_orders = Order.objects.count()
    total_products = 0  # if you have products
    return render(request, 'accounts/admin_dashboard.html', {
        'total_users': total_users,
        'total_orders': total_orders,
        'total_products': total_products,
    })


# ==========================
# User dashboard
# ==========================
@login_required
def user_dashboard(request):
    # Yahan sirf user ka data fetch karenge
    return render(request, 'accounts/user_dashboard.html')


# ==========================
# User management (Admin only)
# ==========================
@login_required
@user_passes_test(lambda u: u.is_staff)
def user_management(request):
    users = User.objects.filter(is_staff=False)
    return render(request, 'accounts/user_management.html', {'users': users})


@login_required
@user_passes_test(lambda u: u.is_staff)
def add_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('user_management')
    else:
        form = UserForm()
    return render(request, 'accounts/user_form.html', {'form': form, 'form_title': 'Add New User'})


@login_required
@user_passes_test(lambda u: u.is_staff)
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('user_management')
    else:
        form = UserForm(instance=user)
    return render(request, 'accounts/user_form.html', {'form': form, 'form_title': 'Edit User'})


@login_required
@user_passes_test(lambda u: u.is_staff)
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('user_management')


# ==========================
# CustomUser Add/Edit (if using CustomUser model)
# ==========================
@login_required
@user_passes_test(lambda u: u.is_staff)
def add_custom_user(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_management')
    else:
        form = CustomUserForm()
    return render(request, 'accounts/user_form.html', {'form': form, 'form_title': 'Add New User'})


@login_required
@user_passes_test(lambda u: u.is_staff)
def edit_custom_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    if request.method == 'POST':
        form = CustomUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_management')
    else:
        form = CustomUserForm(instance=user)
    return render(request, 'accounts/user_form.html', {'form': form, 'form_title': 'Edit User'})



from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):
    return render(request, 'admin_panel/dashboard.html')




from django.shortcuts import render
from orders.models import Order
from customers.models import Customer

def admin_dashboard(request):
    total_orders = Order.objects.count()
    total_customers = Customer.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    recent_orders = Order.objects.order_by('-id')[:5]

    context = {
        'total_orders': total_orders,
        'total_customers': total_customers,
        'pending_orders': pending_orders,
        'recent_orders': recent_orders,
    }

    return render(request, 'admin_panel/dashboard.html', context)

