from __future__ import annotations

from typing import List, Literal

from pydantic import BaseModel, Field

# -------------------------
# Multibuy + Tag Models
# -------------------------


class MultibuyData(BaseModel):
    quantity: int | None = Field(default=None, alias="Quantity")
    price: float | None = Field(default=None, alias="Price")
    cup_tag: str | None = Field(default=None, alias="CupTag")


class CentreTag(BaseModel):
    tag_content: str | None = Field(default=None, alias="TagContent")
    tag_link: str | None = Field(default=None, alias="TagLink")
    fallback_text: str | None = Field(default=None, alias="FallbackText")
    tag_type: str | None = Field(default=None, alias="TagType")
    promotion_type: str | None = Field(default=None, alias="PromotionType")

    multibuy_data: MultibuyData | None = Field(default=None, alias="MultibuyData")


class ImageTag(BaseModel):
    tag_content: str | None = Field(default=None, alias="TagContent")
    fallback_text: str | None = Field(default=None, alias="FallbackText")
    tag_type: str | None = Field(default=None, alias="TagType")

    multibuy_data: MultibuyData | None = Field(default=None, alias="MultibuyData")


class HeaderTag(BaseModel):
    tag_content_text: str | None = Field(default=None, alias="TagContentText")
    promotion_type: str | None = Field(default=None, alias="PromotionType")


class FooterTag(BaseModel):
    tag_type: str | None = Field(default=None, alias="TagType")


# -------------------------
# Rating
# -------------------------


class Rating(BaseModel):
    review_count: int | None = Field(default=None, alias="ReviewCount")
    rating_count: int | None = Field(default=None, alias="RatingCount")
    rating_sum: int | None = Field(default=None, alias="RatingSum")

    average: float | None = Field(default=None, alias="Average")

    one_star_count: int | None = Field(default=None, alias="OneStarCount")
    two_star_count: int | None = Field(default=None, alias="TwoStarCount")
    three_star_count: int | None = Field(default=None, alias="ThreeStarCount")
    four_star_count: int | None = Field(default=None, alias="FourStarCount")
    five_star_count: int | None = Field(default=None, alias="FiveStarCount")


# -------------------------
# Additional Attributes (expanded)
# -------------------------


class AdditionalAttributes(BaseModel):
    sap_department_name: str | None = Field(default=None, alias="sapdepartmentname")
    sap_category_name: str | None = Field(default=None, alias="sapcategoryname")
    sap_segment_name: str | None = Field(default=None, alias="sapsegmentname")
    sap_subcategory_name: str | None = Field(default=None, alias="sapsubcategoryname")

    brand: str | None = Field(default=None, alias="brand")
    ingredients: str | None = Field(default=None, alias="ingredients")

    product_image_count: str | None = Field(default=None, alias="productimagecount")
    product_images: str | None = Field(default=None, alias="productimages")

    contains_gluten: str | None = Field(default=None, alias="containsgluten")
    contains_nuts: str | None = Field(default=None, alias="containsnuts")
    allergen_contains: str | None = Field(default=None, alias="allergencontains")

    health_star_rating: str | None = Field(default=None, alias="healthstarrating")


# -------------------------
# Product
# -------------------------


class Product(BaseModel):
    stock_code: int = Field(alias="Stockcode")
    barcode: str | None = Field(default=None, alias="Barcode")

    gtin_format: int | None = Field(default=None, alias="GtinFormat")

    name: str = Field(alias="Name")
    display_name: str | None = Field(default=None, alias="DisplayName")
    description: str | None = Field(default=None, alias="Description")
    full_description: str | None = Field(default=None, alias="FullDescription")

    price: float | None = Field(default=None, alias="Price")
    was_price: float | None = Field(default=None, alias="WasPrice")

    instore_price: float | None = Field(default=None, alias="InstorePrice")

    cup_price: float | None = Field(default=None, alias="CupPrice")
    instore_cup_price: float | None = Field(default=None, alias="InstoreCupPrice")
    cup_string: str | None = Field(default=None, alias="CupString")

    unit: str | None = Field(default=None, alias="Unit")
    package_size: str | None = Field(default=None, alias="PackageSize")

    min_weight_price: float | None = Field(default=None, alias="MinWeightPrice")
    max_weight_price: float | None = Field(default=None, alias="MaxWeightPrice")

    is_in_stock: bool | None = Field(default=None, alias="IsInStock")
    is_available: bool | None = Field(default=None, alias="IsAvailable")
    is_on_special: bool | None = Field(default=None, alias="IsOnSpecial")
    is_pm_delivery: bool | None = Field(default=None, alias="IsPmDelivery")

    is_for_collection: bool | None = Field(default=None, alias="IsForCollection")
    is_for_delivery: bool | None = Field(default=None, alias="IsForDelivery")
    is_for_express: bool | None = Field(default=None, alias="IsForExpress")

    small_image: str | None = Field(default=None, alias="SmallImageFile")
    medium_image: str | None = Field(default=None, alias="MediumImageFile")
    large_image: str | None = Field(default=None, alias="LargeImageFile")

    details_image_paths: List[str] = Field(
        default_factory=list, alias="DetailsImagePaths"
    )

    supply_limit: int | None = Field(default=None, alias="SupplyLimit")
    supply_limit_message: str | None = Field(default=None, alias="SupplyLimitMessage")

    next_availability_date: str | None = Field(
        default=None, alias="NextAvailabilityDate"
    )

    centre_tag: CentreTag | None = Field(default=None, alias="CentreTag")
    image_tag: ImageTag | None = Field(default=None, alias="ImageTag")
    header_tag: HeaderTag | None = Field(default=None, alias="HeaderTag")
    footer_tag: FooterTag | None = Field(default=None, alias="FooterTag")

    rating: Rating | None = Field(default=None, alias="Rating")

    additional_attributes: AdditionalAttributes | None = Field(
        default=None, alias="AdditionalAttributes"
    )


# -------------------------
# Product grouping (fixes nested structure)
# -------------------------


class ProductGroup(BaseModel):
    name: str | None = Field(default=None, alias="Name")
    display_name: str | None = Field(default=None, alias="DisplayName")

    products: List[Product] = Field(default_factory=list, alias="Products")


# -------------------------
# Aggregations (facets)
# -------------------------


class AggregationFilter(BaseModel):
    name: str = Field(alias="Name")
    term: str = Field(alias="Term")
    count: int | None = Field(default=None, alias="Count")


class AggregationGroup(BaseModel):
    name: str = Field(alias="Name")
    display_name: str | None = Field(default=None, alias="DisplayName")

    results: List[AggregationFilter] | None = Field(default=None, alias="Results")


# -------------------------
# Root response
# -------------------------


SearchSortTypes = Literal[
    "TraderRelevance",  # Relavance
    "Specials",  # Specials
    "Name",  # Name (A-Z)
    "NameDesc",  # Name (Z-A)
    "AvailableDateDesc",  # New
    "PriceAsc",  # Price Low to High
    "PriceDesc",  # Price High to Low
    "CUPAsc"  # Unit price Low to High
    "CUPDesc",  # Unit price High to Low
]


class SearchResponse(BaseModel):
    products: List[ProductGroup] = Field(default_factory=list, alias="Products")

    search_results_count: int | None = Field(default=None, alias="SearchResultsCount")

    aggregations: List[AggregationGroup] = Field(
        default_factory=list, alias="Aggregations"
    )
