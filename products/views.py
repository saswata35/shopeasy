from django.shortcuts import render

from products.models import Product

# Create your views here.

def product_list(request):
    data = Product.objects.all()

    # context = {
    #    "products": data,
    # }

    # SELECT * FROM products;

    return render(
        request,
        "products/product_list.html",
        #context
        {"products": data},
        )
def product_details(request, id, status):
    data = Product.objects.get(id=id)