from .models import Product,Category
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import UserProfile
from inshop.forms import RegisterForm
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from .cart import Cart
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_cookie

def home(request):
  return render(request, 'inshop/home.html')


@login_required
@vary_on_cookie
@cache_page(60 * 5)
def product_detail(request, pk):
  product = get_object_or_404(Product, pk=pk)
  return render(request, 'inshop/product_detail.html', {'product': product})


@login_required
def profile_view(request):
  profile, created = UserProfile.objects.get_or_create(user=request.user)
  return render(request, 'inshop/profile.html', {'profile': profile})

def register_view(request):
  if request.method == 'POST':
    form = RegisterForm(request.POST)
    if form.is_valid():
      user = form.save()
      login(request, user)
      return redirect('inshop:catalog')
  else:
    form = RegisterForm()

  return render(request, 'inshop/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('inshop:catalog')
    else:
        form = AuthenticationForm()
    return render(request, 'inshop/login.html', {'form': form})


def logout_view(request):
  logout(request)
  return redirect('inshop:home')

@login_required
@vary_on_cookie
@cache_page(60 * 5)
def catalog_view(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    query = request.GET.get('q')
    category_id = request.GET.get('category')
    sort = request.GET.get('sort')

    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    if category_id:
        products = products.filter(category_id=category_id)

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')

    context = {
        'products': products,
        'categories': categories,
        'selected_category': category_id,
        'query': query,
    }
    return render(request, 'inshop/catalog.html', context)

def cart_add(request, product_id):
  cart = Cart(request)
  product = get_object_or_404(Product, id=product_id)
  cart.add(product)
  return redirect('inshop:cart_detail')


def cart_remove(request, product_id):
  cart = Cart(request)
  product = get_object_or_404(Product, id=product_id)
  cart.remove(product)
  return redirect('inshop:cart_detail')


def cart_detail(request):
  cart = Cart(request)
  return render(request, 'inshop/cart_detail.html', {'cart': cart})

from .forms import ShippingAddressForm
from .models import Order, OrderItem


def order_create(request):
    cart = Cart(request)
    if not cart.cart:
        return redirect('inshop:catalog')

    if request.method == 'POST':
        form = ShippingAddressForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                total_price=cart.get_total_price(),
            )

            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity'],
                )

            address = form.save(commit=False)
            address.order = order
            address.save()

            cart.clear()
            return render(request, 'inshop/order_created.html', {'order': order})
    else:
        form = ShippingAddressForm()

    return render(request, 'inshop/checkout.html', {'cart': cart, 'form': form})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-id')
    return render(request, 'inshop/order_history.html', {'orders': orders})

from django.contrib.auth.decorators import login_required
from .models import UserProfile
from .forms import UserUpdateForm, ProfileUpdateForm

@login_required
def profile_edit(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('inshop:profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    return render(request, 'inshop/profile_edit.html', {
        'u_form': u_form,
        'p_form': p_form,
        'profile': profile,
    })