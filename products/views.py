from decimal import Decimal, InvalidOperation
import json
from django.shortcuts import render
from django.http.response import Http404
from django.http.request import HttpRequest
from django.http.response import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from products.models import Category, Product


class NotFound(Exception):
    pass


@csrf_exempt
@require_http_methods(["GET", "POST"])
def product_list(request: HttpRequest):
    if request.method == "POST":
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON body"}, status=400)

        name = body.get("name")
        price = body.get("price")
        stock = body.get("stock")
        sku = body.get("sku")
        category_id = body.get("category_id")

        if not name or price is None or stock is None or not sku or category_id is None:
            return JsonResponse(
                {"error": "Missing required fields: name, price, stock, sku, category_id"},
                status=400,
            )

        try:
            price_val = Decimal(str(price))
            stock_val = int(stock)
        except (InvalidOperation, ValueError):
            return JsonResponse({"error": "Invalid price or stock value"}, status=400)

        try:
            category = Category.objects.get(pk=category_id)
        except Category.DoesNotExist:
            return JsonResponse({"error": "Category not found"}, status=404)

        new_product = Product.objects.create(
            name=name,
            price=price_val,
            stock=stock_val,
            sku=sku,
            category=category,
        )

        return JsonResponse(
            {
                "id": new_product.id,
                "name": new_product.name,
                "price": str(new_product.price),
                "stock": new_product.stock,
                "sku": new_product.sku,
                "category_id": new_product.category_id,
            },
            status=201,
        )

    qs = Product.objects.all()
    max_price = request.GET.get("max_price")
    if max_price:
        try:
            qs = qs.filter(price__lte=Decimal(max_price))
        except InvalidOperation:
            pass

    return render(
        request,
        "products/product_list.html",
        {"products": qs},
    )


def product_search(request: HttpRequest):
    q = request.GET.get("q", "").strip()
    if not q:
        raise Http404("Please provide a search query.")

    product = Product.objects.filter(name__iexact=q).first()
    if not product:
        raise Http404(f"Product with name '{q}' is not found.")

    return render(
        request,
        "products/product_details.html",
        {"data": product},
    )


def product_details(request: HttpRequest, pk: int):
    try:
        try:
            qs = Product.objects.get(pk=pk)
        except Product.DoesNotExist as exc:
            raise NotFound(f"Product with id '{pk}' does not exist.") from exc
    except NotFound as exc:
        raise Http404(str(exc)) from exc

    return render(
        request,
        "products/product_details.html",
        {"data": qs},
    )


def product_json(request: HttpRequest, pk: int):
    try:
        data = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return JsonResponse(
            {
                "error": f"Product with id '{pk}' does not exist",
                "status code": 404,
            },
            status=404,
        )

    return JsonResponse(
        {
            "id": data.id,
            "name": data.name,
            "price": str(data.price),
            "stock": data.stock,
        }
    )


def trigger_404_page(request):
    # Option A: raises Http404 so Django's 404 handler renders templates/404.html
    # (Requires DEBUG = False in settings.py)
    raise Http404("Requested item not found")


def preview_404_page(request):
    # Option B: renders 404.html directly even if DEBUG = True
    return render(request, "404.html", status=404)
