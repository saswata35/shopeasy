from django.urls import path
from .views import product_list,product_details

urlpatterns = [
    path("", product_list, name="product-list"), 
    path("<int:id>/<str:status>", product_details, name="product-detail"),
]

# https://localhost:8000/products/