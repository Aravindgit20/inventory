from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import ProductForm, StockAdjustForm
from .models import Product

CATEGORY_CHOICES = [
    'Electronics', 'Accessories', 'Office Supplies', 'Furniture', 'Packaging', 'General',
]


def _common(request):
    products = Product.objects.all()
    q = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    status = request.GET.get('status', '')
    if q:
        products = products.filter(Q(name__icontains=q) | Q(sku__icontains=q))
    if category:
        products = products.filter(category=category)
    if status == 'out':
        products = products.filter(quantity=0)
    elif status == 'low':
        products = products.filter(quantity__gt=0, quantity__lte=10)
    elif status == 'in':
        products = products.filter(quantity__gt=10)
    return products, q, category, status


def dashboard(request):
    products = Product.objects.all()
    stats = {
        'total': products.count(),
        'stock': products.aggregate(s=Sum('quantity'))['s'] or 0,
        'low': products.filter(quantity__gt=0, quantity__lte=10).count(),
        'out': products.filter(quantity=0).count(),
    }
    attention = products.filter(quantity__lte=10).order_by('quantity')[:6]
    recent = products.order_by('-updated_at')[:5]
    return render(request, 'inventory/dashboard.html', {
        'stats': stats, 'attention': attention, 'recent': recent,
        'active': 'dashboard',
    })


def product_list(request):
    products, q, category, status = _common(request)
    return render(request, 'inventory/product_list.html', {
        'products': products, 'q': q, 'category': category, 'status': status,
        'categories': CATEGORY_CHOICES, 'active': 'products',
    })


def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'inventory/product_form.html', {
        'form': form, 'title': 'Add New Product', 'active': 'products',
        'categories': CATEGORY_CHOICES,
    })


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'inventory/product_form.html', {
        'form': form, 'title': f'Edit Product: {product.name}', 'active': 'products',
        'categories': CATEGORY_CHOICES,
    })


@require_POST
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('product_list')


@require_POST
def stock_adjust(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = StockAdjustForm(request.POST)
    if form.is_valid():
        delta = form.cleaned_data['delta']
        product.quantity = max(0, product.quantity + delta)
        product.save()
    next_url = request.POST.get('next') or reverse('product_list')
    return redirect(next_url)
