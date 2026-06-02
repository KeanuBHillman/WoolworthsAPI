# Woolworths API

Simple Python wrapper for querying Woolworths products.

## Installation

```bash
uv add git+https://github.com/KeanuBHillman/WoolworthsAPI
```

## Search Products

Search for products by keyword.

```python
from src.woolworths_api import search_products

result = search_products("coke")

for group in result.products:
    for product in group.products:
        print(product.name, product.price)
```

### Parameters

```python
search_products(
    search_term: str,
    page_number: int = 1,
    hide_everyday_market: bool = True,
    sort_type: SearchSortTypes = "TraderRelevance",
    hide_unavailable_products: bool = False,
)
```

---

## Get Products

Retrieve products directly by Woolworths product IDs.

```python
from src.woolworths_api import get_products

products = get_products([
    "964292",
    "479502",
])

for product in products:
    print(product.name, product.price)
```

### Parameters

```python
get_products(
    product_ids: list[str],
)
```

---

## Product Fields

Common fields available on a product:

```python
product.stock_code
product.name
product.price
product.barcode
product.package_size
product.is_in_stock
```
