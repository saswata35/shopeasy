from django.urls import path

# from .views import product_list,product_details



from . import views



app_name = "products"



urlpatterns = [

# https://localhost:8000/products/

path("", views.product_list, name="list"),

path("search/", views.product_search, name="search"),

path("<int:pk>/", views.product_details, name="details"),

path("api/<int:pk>/",views.product_json, name="json"),

path("404-test/", views.trigger_404_page, name="404_test"),

path("404-preview/", views.preview_404_page, name="404_preview"),

# path("<int:id>/<str:status>", views.product_details, name="product-details"),

]



# https://localhost:8000/products/