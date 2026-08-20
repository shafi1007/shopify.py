from django.core.management.base import BaseCommand
from products.models import Product, ShopifyCategory


class Command(BaseCommand):
    help = "Test Shopify classification on a sample of products"

    def find_category(self, exact_paths):
        """
        Return the first Shopify category whose full_path
        exactly matches one of the supplied paths.
        """
        for path in exact_paths:
            category = ShopifyCategory.objects.filter(
                full_path=path
            ).first()

            if category:
                return category

        return None

    def classify_product(self, product):
        """
        Rule-based Shopify classification.

        This function only returns a category and confidence.
        It does not save anything to the database.
        """

        name = (product.name or "").lower()
        sub_category = (product.sub_category or "").lower()
        company_category = (product.category or "").lower()
        description = (product.description or "").lower()
        bullets = (product.bullets or "").lower()
        materials = (product.materials or "").lower()

        text = " ".join(
            [
                name,
                sub_category,
                company_category,
                description,
                bullets,
                materials,
            ]
        )

        # =========================================================
        # 1. OUTDOOR FURNITURE
        # =========================================================

        is_outdoor = (
            "outdoor" in text
            or "patio" in text
            or "garden" in text
        )

        if is_outdoor:

            # Outdoor ottomans
            if "ottoman" in name:
                category = self.find_category(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Ottomans",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Outdoor loveseats
            if "loveseat" in name:
                category = self.find_category(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas > Loveseat Sofas",
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Outdoor sectionals
            if "sectional" in name:
                category = self.find_category(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas > Sectional Sofas",
                        "Furniture > Outdoor Furniture > Outdoor Sectional Sofa Units",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Outdoor sofas
            if "sofa" in name:
                category = self.find_category(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Outdoor chaise
            if "chaise" in name:
                category = self.find_category(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chaises",
                        "Furniture > Outdoor Furniture > Outdoor Seating",
                        "Furniture > Outdoor Furniture",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Outdoor armchairs
            if "armchair" in name:
                category = self.find_category(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chairs > Armchairs",
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chairs",
                        "Furniture > Outdoor Furniture > Outdoor Seating",
                        "Furniture > Chairs",
                    ]
                )

                if category:
                    return category, "HIGH"

        # =========================================================
        # 2. SOFAS
        # =========================================================

        if "sofa" in name:

            # Sectional sofa
            if "sectional" in name:
                category = self.find_category(
                    [
                        "Furniture > Sofas > Sectional Sofas",
                        "Furniture > Sofas",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Loveseat
            if "loveseat" in name:
                category = self.find_category(
                    [
                        "Furniture > Sofas > Loveseat Sofas",
                        "Furniture > Sofas",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Sofa bed
            if "sofa bed" in name or "sleeper sofa" in name:
                category = self.find_category(
                    [
                        "Furniture > Sofas > Sofa Beds",
                        "Furniture > Sofas",
                    ]
                )

                if category:
                    return category, "HIGH"

            # Normal sofa
            category = self.find_category(
                [
                    "Furniture > Sofas",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 3. OTTOMANS
        # =========================================================

        if "ottoman" in name:
            category = self.find_category(
                [
                    "Furniture > Ottomans",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 4. OFFICE CHAIRS
        # =========================================================

        if (
            "office chair" in name
            or "office chair" in sub_category
            or "office furniture" in company_category
        ):
            category = self.find_category(
                [
                    "Furniture > Office Furniture > Office Chairs",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 5. BAR STOOLS
        # =========================================================

        if (
            "bar stool" in name
            or "counter stool" in name
            or "bar and counter stools" in sub_category
        ):
            category = self.find_category(
                [
                    "Furniture > Chairs > Table & Bar Stools > Bar Stools",
                    "Furniture > Chairs > Table & Bar Stools",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 6. ARMCHAIRS
        # =========================================================

        if "armchair" in name:
            category = self.find_category(
                [
                    "Furniture > Chairs > Armchairs",
                    "Furniture > Chairs & Armchairs",
                    "Furniture > Chairs",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 7. DINING / SIDE / ACCENT CHAIRS
        # =========================================================

        if (
            "side chair" in name
            or "dining chair" in name
            or "accent chair" in name
        ):
            category = self.find_category(
                [
                    "Furniture > Chairs",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 8. DINING TABLES
        # =========================================================

        if (
            "dining table" in name
            or "dining tables" in sub_category
            or "bar and dining tables" in sub_category
        ):
            category = self.find_category(
                [
                    "Furniture > Tables",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 9. COFFEE TABLES
        # =========================================================

        if "coffee table" in name:
            category = self.find_category(
                [
                    "Furniture > Tables",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 10. SIDE TABLES
        # =========================================================

        if "side table" in name:
            category = self.find_category(
                [
                    "Furniture > Tables",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 11. PENCIL HOLDERS
        # =========================================================

        if (
            "pencil holder" in name
            or "pen holder" in name
        ):
            category = self.find_category(
                [
                    "Office Supplies > Desk Accessories",
                    "Office Supplies",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 12. TRASH / WASTE BINS
        # =========================================================

        if (
            "trash bin" in name
            or "waste bin" in name
            or "garbage bin" in name
            or "trash can" in name
            or "wastebasket" in name
        ):
            category = self.find_category(
                [
                    "Home & Garden > Household Supplies > Waste Containment > Trash Cans & Wastebaskets > Trash Cans",
                    "Home & Garden > Household Supplies > Waste Containment > Trash Cans & Wastebaskets",
                ]
            )

            if category:
                return category, "HIGH"

        # =========================================================
        # 13. FALLBACK
        # =========================================================

        return None, "LOW"

    def handle(self, *args, **options):

        products = Product.objects.all()[:50]

        if not products.exists():
            self.stdout.write(
                self.style.ERROR("No products found.")
            )
            return

        self.stdout.write("")
        self.stdout.write("=" * 90)
        self.stdout.write("SHOPIFY CLASSIFICATION TEST")
        self.stdout.write("=" * 90)

        for product in products:

            category, confidence = self.classify_product(product)

            self.stdout.write("")
            self.stdout.write(
                f"PRODUCT {product.id}: {product.name}"
            )

            self.stdout.write(
                f"COMPANY: {product.category} / "
                f"{product.sub_category}"
            )

            if category:
                self.stdout.write(
                    f"SHOPIFY: {category.full_path}"
                )

                self.stdout.write(
                    f"CONFIDENCE: {confidence}"
                )

            else:
                self.stdout.write(
                    "SHOPIFY: NO MATCH"
                )

                self.stdout.write(
                    "CONFIDENCE: LOW"
                )

        self.stdout.write("")
        self.stdout.write("=" * 90)
        self.stdout.write(
            "TEST COMPLETE - NO DATABASE RECORDS WERE CHANGED"
        )
        self.stdout.write("=" * 90)