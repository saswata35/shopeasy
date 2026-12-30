import json
import math
from django.db.models import Q, F
from django.forms.models import model_to_dict
from django.http.request import HttpRequest
from django.http.response import Http404, JsonResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods

from products.models import Category, Product
from utils.tools import generate_sku

PAGE_SIZE = 5

# @csrf_exempt
# @require_http_methods(["GET", "POST"])
# @require_GET
def get_products(request: HttpRequest):
    # if request.method == "POST":
    #     try:
    #         body = json.loads(request.body)
    #     except json.JSONDecodeError:
    #         return JsonResponse({"error": "Invalid JSON payload", "status": 400})

    #     required_fields = ["name", "price", "stock", "category"]
    #     if not all(field in body for field in required_fields):
    #         return JsonResponse({"error": "Missing required field", "status": 400})

    #     try:
    #         category = Category.objects.get(slug=body["category"])
    #     except Category.DoesNotExist:
    #         return JsonResponse(
    #             {"error": f"Category {body['category']} does not exist."},
    #             status=404,
    #         )
    #         # raise Http404(f"Category {body['category']} does not exist.")

    #     product = Product.objects.create(
    #         name=body["name"],
    #         price=body["price"],
    #         stock=body["stock"],
    #         category=category,
    #     )

    #     product.sku = generate_sku(product)
    #     product.save()

    #     return JsonResponse(
    #         {
    #             "message": "Product created!",
    #             "data": model_to_dict(product, exclude=["price"]),
    #         },
    #         status=201,
    #     )

    q = request.GET
    max_price = q.get("max_price")

    page = int(q.get("page", "1").strip())

    search = q.get("q", "").strip().casefold()

    qs = Product.objects.select_related("category").order_by("id")

    if max_price:
        try:
            qs = qs.filter(price__lte=float(max_price))
        except ValueError:
            return HttpResponseBadRequest("max_price must be a number")
            # return JsonResponse({"error": "max_price must be a number"}, status=400)

    if search:
        qs = qs.filter(name__icontains=search)

    # qs=qs[:PAGE_SIZE]

    total = qs.count()

    start = (page - 1) * PAGE_SIZE

    end = page * PAGE_SIZE

    qs = qs[start:end]

    # qs = qs[0:5]

    # qs = qs[5:10]

    # qs = qs[10:15]

    # first_index = (page_num - 1) * size

    # second_index = (page_num) * size

    result = list(qs.values("id", "name", "price", "stock", "category__name"))

    return render(
        request,
        "products/home.html",
        {"products": result,
         "page":{
             "prev" : max(page - 1, 1),
             "next" : min(page + 1, math.ceil(total / PAGE_SIZE)),
         },
        },
    )


# @require_GET
def details(request: HttpRequest, pk: int):
    try:
        qs = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        raise Http404("Product not found")

    return render(
        request,
        "products/details.html",
        {"data": qs},
    )


# def product_json(_, pk: int):
#     try:
#         qs = Product.objects.select_related("category").get(pk=pk)
#     except Product.DoesNotExist:
#         return JsonResponse({"error": "Product not found"}, status=404)

#     data = model_to_dict(
#         qs,
#         fields=["id", "name", "price", "stock", "sku", "category"],
#     )

#     return JsonResponse(data)


# @require_GET
# def search(request: HttpRequest):
#     query = request.GET.get("q", "").strip().casefold()

#     if not query:
#         raise Http404("Please provide a query")

#     qs = Product.objects.filter(name__icontains=query)
#     qs = qs.select_related("category")
#     result = list(qs.values("id", "name", "price", "stock", "category__name"))

#     # if not result:
#     #     return JsonResponse({"error": "No match found"}, status=404)

#     # return JsonResponse(result, status=200, safe=False)

#     return render(
#         request,
#         "products/home.html",
#         {"products": result},
#     )


# --- Class notes / ORM examples (keep commented out so they don't run on import) ---
# UPSERT -> UPDATE or INSERT
# obj -> the data
# created -> true/false
#
# obj, created = Category.objects.get_or_create(
#     name="Toys",
#     defaults={"slug": "toys"},
# )
#
# Product.objects.filter(price__lt=20, stock__gt=300)  # AND
# Product.objects.filter(Q(price__lt=20) | Q(stock__gt=300))  # OR
#
# p = Product.objects.get(pk=1)
# # +10% of Price
# new_price = p.price * 1.10
# p.price = new_price
# p.save()
#
# from django.db.models import F
# Product.objects.update(price=F("price") * 1.10)
