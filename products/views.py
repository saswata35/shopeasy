import json
from django.shortcuts import render, redirect
from django.http.response import Http404, HttpResponse
# from django.urls import reverse
from django.http.request import HttpRequest
from django.http.response import JsonResponse
from django.views.decorators.http import require_GET, require_POST, require_http_methods
from django.views.decorators.csrf import csrf_exempt
# from products.models import Product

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

# @require_GET
# @require_POST
@csrf_exempt
@require_http_methods(["GET","POST"])
def product_list(request: HttpRequest):

    if request.method == "POST":
        # TODO : add a temp data to the temp_data list
        # but this data should be coming from POST JSON Body
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON body"}, status=400)

        name = body.get("name")
        price = body.get("price")
        stock = body.get("stock")

        if not name or price is None or stock is None:
            return JsonResponse(
                {"error": "Missing required fields: name, price, stock"},
                status=400,
            )

        next_id = max((item["id"] for item in temp_data), default=0) + 1
        new_product = {
            "id": next_id,
            "name": name,
            "price": float(price),
            "stock": int(stock),
        }
        temp_data.append(new_product)

        return JsonResponse(new_product, status=201)
    # data = Product.objects.all()

    # url = reverse("products:details", kwargs={"pk": 7})
    # print(url)
    
    # context = {
    #    "products": data,
    # }

    # SELECT * FROM products;

    data = temp_data[:]

    max_price = request.GET.get("max_price")

    if max_price:
        for pr in temp_data:
            # if i["price"] >= max_price:
                # data.append(i)
              if int(pr["price"]) > int(max_price):
                data.remove(pr)

    return render(
        request,
        "products/product_list.html",
        #context
        # {"products": temp_data},
        {"products": data},
        )

def product_search(request: HttpRequest):
    q = request.GET.get("q", "")
    if not q:
        raise Http404("Please provide a search query.")
    
    try:
        query = q.strip()
        data = next((x for x in temp_data if x["name"].casefold() == query.casefold()))

    except Exception as e:
        raise Http404(f"Product with name '{q}' is not found.") 

    return render(
        request,
        "products/product_details.html",
        {"data": data}
    )
def product_details(request,pk):
    data = {}
    for i in temp_data:
        if i["id"] == pk:
            data = i
            break
    if not data:
       # print("empty data")
       # return Http404(f"Product with id {pk} does not exist")
       # return redirect("products:list")
       raise Http404(f"Product with ID '{pk}' is not found.")
    return render(
        request,
        "products/product_details.html",
        {"data": data}
    )
def product_json(request,pk : int):
    data = {}
    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
        return JsonResponse({
            "error": f"Product with id '{pk}' does not exist", "status code":404,
        }, status=404)
    return JsonResponse({
        "id" : data["id"],
        "name" : data["name"],
        "price" : data["price"],
        "stock" : data["stock"]
    })

def trigger_404_page(request):
    # Option A: raises Http404 so Django's 404 handler renders templates/404.html
    # (Requires DEBUG = False in settings.py)
    raise Http404("Requested item not found")

def preview_404_page(request):
    # Option B: renders 404.html directly even if DEBUG = True
    return render(request, "404.html", status=404)