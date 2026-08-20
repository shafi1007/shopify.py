from django.db import models


class Product(models.Model):
    # Product identification
    product_number = models.CharField(max_length=100, blank=True, null=True)
    model_number = models.CharField(max_length=100, blank=True, null=True)

    # Product information
    name = models.CharField(max_length=500)
    description = models.TextField(blank=True, null=True)
    bullets = models.TextField(blank=True, null=True)
    set_includes = models.TextField(blank=True, null=True)

    # Existing catalogue classification
    category = models.CharField(max_length=255, blank=True, null=True)
    sub_category = models.CharField(max_length=255, blank=True, null=True)
    collection_name = models.CharField(max_length=255, blank=True, null=True)

    # Product characteristics
    color_collection = models.CharField(max_length=255, blank=True, null=True)
    product_color = models.CharField(max_length=255, blank=True, null=True)
    materials = models.TextField(blank=True, null=True)
    product_weight = models.CharField(max_length=100, blank=True, null=True)
    product_dimensions = models.CharField(max_length=500, blank=True, null=True)

    assembly_required = models.CharField(max_length=100, blank=True, null=True)
    is_set = models.CharField(max_length=100, blank=True, null=True)
    stackable = models.CharField(max_length=100, blank=True, null=True)
    country_of_origin = models.CharField(max_length=255, blank=True, null=True)

    # Pricing
    item_cost = models.CharField(max_length=100, blank=True, null=True)
    map_price = models.CharField(max_length=100, blank=True, null=True)
    msrp = models.CharField(max_length=100, blank=True, null=True)

    # Images
    image_1 = models.URLField(max_length=1000, blank=True, null=True)
    image_2 = models.URLField(max_length=1000, blank=True, null=True)
    image_3 = models.URLField(max_length=1000, blank=True, null=True)
    image_4 = models.URLField(max_length=1000, blank=True, null=True)
    image_5 = models.URLField(max_length=1000, blank=True, null=True)
    image_6 = models.URLField(max_length=1000, blank=True, null=True)
    image_7 = models.URLField(max_length=1000, blank=True, null=True)
    image_8 = models.URLField(max_length=1000, blank=True, null=True)
    image_9 = models.URLField(max_length=1000, blank=True, null=True)
    image_10 = models.URLField(max_length=1000, blank=True, null=True)
    image_11 = models.URLField(max_length=1000, blank=True, null=True)
    image_12 = models.URLField(max_length=1000, blank=True, null=True)
    image_13 = models.URLField(max_length=1000, blank=True, null=True)
    image_14 = models.URLField(max_length=1000, blank=True, null=True)
    image_15 = models.URLField(max_length=1000, blank=True, null=True)
    image_16 = models.URLField(max_length=1000, blank=True, null=True)
    image_17 = models.URLField(max_length=1000, blank=True, null=True)
    image_18 = models.URLField(max_length=1000, blank=True, null=True)
    image_19 = models.URLField(max_length=1000, blank=True, null=True)
    image_20 = models.URLField(max_length=1000, blank=True, null=True)

    # Shipping
    shipping_method = models.CharField(max_length=255, blank=True, null=True)
    total_box_count = models.CharField(max_length=100, blank=True, null=True)
    pallet_count = models.CharField(max_length=100, blank=True, null=True)
    shipping_weight = models.CharField(max_length=100, blank=True, null=True)
    total_cbm = models.CharField(max_length=100, blank=True, null=True)
    package_dimensions = models.CharField(max_length=500, blank=True, null=True)

    # Product URL
    product_url = models.URLField(max_length=1000, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ShopifyCategory(models.Model):
    """
    Stores the Shopify taxonomy category hierarchy.
    """

    shopify_id = models.CharField(
        max_length=255,
        unique=True
    )

    name = models.CharField(
        max_length=500
    )

    full_path = models.TextField(
        blank=True,
        null=True
    )

    parent = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="children"
    )

    attributes = models.JSONField(
        default=list,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.full_path or self.name


class ClassificationResult(models.Model):
    """
    Stores the Shopify classification result for a product.
    """

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("processing", "Processing"),
        ("completed", "Completed"),
        ("failed", "Failed"),
        ("manual_review", "Manual Review"),
    ]

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name="classification"
    )

    category = models.ForeignKey(
        ShopifyCategory,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="classifications"
    )

    confidence = models.DecimalField(
        max_digits=5,
        decimal_places=4,
        blank=True,
        null=True
    )

    attributes = models.JSONField(
        default=dict,
        blank=True
    )

    alternative_categories = models.JSONField(
        default=list,
        blank=True
    )

    manual_review = models.BooleanField(
        default=False
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default="pending"
    )

    error_message = models.TextField(
        blank=True,
        null=True
    )

    processed_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.product.name} - {self.status}"