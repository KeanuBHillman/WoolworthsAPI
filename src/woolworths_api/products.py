import json

from .api import woolworthsAPI
from .models import Product, SearchResponse, SearchSortTypes


def get_products(product_ids: list[str]) -> list[Product]:
    return woolworthsAPI.get(f"/ui/products/{','.join(product_ids)}", list[Product])


def search_products(
    search_term: str,
    page_number: int = 1,
    hide_everyday_market: bool = True,
    sort_type: SearchSortTypes = "TraderRelevance",
    hide_unavailable_products: bool = False,
) -> SearchResponse:
    return woolworthsAPI.post(
        "/ui/Search/products",
        SearchResponse,
        headers={
            "Content-Type": "application/json",
        },
        data=json.dumps(
            {
                "EnableAdReRanking": False,
                "ExcludeSearchTypes": ["UntraceableVendors"],
                "Filters": [],
                "GpBoost": 0,
                "IsHideEverydayMarketProducts": hide_everyday_market,
                "IsHideUnavailableProducts": hide_unavailable_products,
                "IsRegisteredRewardCardPromotion": False,
                "IsSpecial": False,
                "Location": f"/shop/search/products?searchTerm={search_term}",
                "PageNumber": page_number,
                "PageSize": 36,
                "SearchTerm": search_term,
                "SortType": sort_type,
            },
        ),
    )
