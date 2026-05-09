from django.shortcuts import render

from django.shortcuts import render
from .models import Category, Product


def categories_view(request):
    categories = Category.objects.all()

    return render(request, 'categories.html', {
        'categories': categories
    })


def products_view(request):
    products = Product.objects.all()

    return render(request, 'products.html', {
        'products': products
    })


def category_products_view(request, category_id):
    category = Category.objects.get(id=category_id)

    products = Product.objects.filter(category=category)

    return render(request, 'category_products.html', {
        'category': category,
        'products': products
    })
