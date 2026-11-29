from .models import Product
from django.shortcuts import redirect, render
from django.db.models import Q

def product_list(request):
    search_query = request.GET.get('search','')
    category_filter = request.GET.get('category', '')
    uom_filter = request.GET.get('uom', '')
    if search_query:
        products = Product.objects.filter(name__icontains=search_query)
    else:
        products = Product.objects.all()

    if category_filter:
        products = products.filter(category=category_filter)
    else:
        products = products.all()

    if uom_filter:
        products = products.filter(uom=uom_filter)
    else:
        products = products.all()
    
    categories = Product.objects.values_list('category', flat=True).distinct()
    uoms = Product.objects.values_list('uom', flat=True).distinct()
    return render(request, 'product_list.html', {'products': products, 'categories': categories, 'uoms': uoms})

def index(request):
    productcount = Product.objects.count()
    return render(request, 'index.html', {'productcount': productcount})

def info(request):
    productcount = Product.objects.count()
    return render(request, 'info.html', {'productcount': productcount})
def product_details(request, product_id):


    product = Product.objects.filter(id=product_id).first()
    return render(request, 'product_details.html', {'product': product})


def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    
    if product:
        cart = request.session.get('cart', [])
        cart.append(product.id)

        request.session['cart'] = cart
        
    return redirect(request.META.get('HTTP_REFERER', '/'))
def cart(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)
    total_price = sum(product.price for product in products)
    cart_items = []
    for product in products:
        quantity = cart.count(product.id)
        cart_items.append({'name': product.name, 'price': product.price, 'quantity': quantity, 'sum_price': product.price * quantity})


    return render(request, 'cart.html', {'products': products, 'total_price': total_price, 'cart_items': cart_items})