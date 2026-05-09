from django.urls import path
from .views import (
    categories_view,
    products_view,
    category_products_view
)

urlpatterns = [
    path('categories/', categories_view, name='categories'),

    path('products/', products_view, name='products'),

    path(
        'category/<int:category_id>/',
        category_products_view,
        name='category_products'
    ),
]