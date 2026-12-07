from django.urls import path
# from .views import product_list,product_details

from . import views

urlpatterns = [
    # https://localhost:8000/products/
    path("", views.product_list, name="product_list"),
    path("<int:pk>/", views.product_details, name="product_details"), 
    # path("<int:id>/<str:status>", views.product_details, name="product-details"),
]

# https://localhost:8000/products/