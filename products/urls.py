from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    # http://localhost:8000/products/
    path("", views.get_products, name="list"),
    # path("search/", views.search, name="search"),
    path("<int:pk>/", views.details, name="details"),
    # path("api/<int:pk>/", views.product_json, name="json"),
    # path("404-test/", views.trigger_404_page, name="404_test"),
    # path("404-preview/", views.preview_404_page, name="404_preview"),
    # path("<int:id>/<str:status>", views.product_details, name="product-details"),
]
