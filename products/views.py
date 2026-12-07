from django.shortcuts import render
from django.http.response import Http404
from django.urls import reverse
from products.models import Product

# Create your views here.

temp_data = [
    {
            "id": 1,
            "name": "Pen",
            "price" : 23.45,
            "stock" : 34

    },
    {
            "id": 2,
            "name": "Pencil",
            "price" : 15.99,
            "stock" : 50
    
    },
    {
            "id": 3,
            "name": "Notebook",
            "price" : 12.50,
            "stock" : 20
        
    },
    {
            "id": 4,
            "name": "Bottle",
            "price" : 25.55,
            "stock" : 30
        
    },
    {
            "id": 5,
            "name": "Foil",
            "price" : 47.35,
            "stock" : 38
        
    },
    {
            "id": 6,
            "name": "Ruler",
            "price" : 66.90,
            "stock" : 42
        
    },
    {
            "id": 7,
            "name": "Tape",
            "price" : 48.80,
            "stock" : 46
        
    },
    {
            "id": 8,
            "name": "Paper",
            "price" : 50.55,
            "stock" : 24
        
    },
    {
            "id": 9,
            "name": "Erasers",
            "price" : 70.25,
            "stock" : 45
        
    },

]
def product_list(request):
    # data = Product.objects.all()

    url = reverse("product_details", kwargs={"pk": 7})
    print(url)
    
    # context = {
    #    "products": data,
    # }

    # SELECT * FROM products;

    return render(
        request,
        "products/product_list.html",
        #context
        {"products": temp_data},
        )
def product_details(request,pk):
    data = {}
    for i in temp_data:
        if i["id"] == pk:
            data = i
            break
    if not data:
       return Http404(f"Product with id {pk} does not exist")
    return render(
        request,
        "products/product_details.html",
        {"data": data}
    )