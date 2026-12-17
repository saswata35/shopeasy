# SE-ABCD-DDMMYY-XXXX
# SE-STRY-121226-0001

from products.models import Product

def generate_sku(p: Product) -> str:
    
    category = p.category.name.upper()
    
    cat = category[:2] + category[-2:]

    date_str = p.created_at.strftime("%d%m%y")

    return f"SE-{cat}-{date_str}-{str(p.pk).zfill(4)}"

# print(generate_sku)