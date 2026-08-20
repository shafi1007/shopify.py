from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils import timezone

from products.models import Product, ShopifyCategory, ClassificationResult


class Command(BaseCommand):
    help = "Classify all products using Shopify taxonomy rules"

    # ============================================================
    # CONFIDENCE VALUES
    # ============================================================

    CONFIDENCE_VALUES = {
        "HIGH": Decimal("0.95"),
        "MEDIUM": Decimal("0.75"),
        "LOW": Decimal("0.25"),
    }

    # ============================================================
    # CATEGORY FINDER
    # ============================================================

    def find_category(self, paths):
        """
        Find the first ShopifyCategory whose full_path exactly
        matches one of the supplied paths.
        """

        for path in paths:
            category = ShopifyCategory.objects.filter(
                full_path=path
            ).first()

            if category:
                return category

        return None

    # ============================================================
    # CATEGORY RESULT
    # ============================================================

    def result(self, paths, confidence="HIGH"):
        """
        Return category + confidence label.
        """

        category = self.find_category(paths)

        if category:
            return category, confidence

        return None, "LOW"

    # ============================================================
    # CLASSIFICATION
    # ============================================================

    def classify_product(self, product):
        """
        Rule-based Shopify product classification.

        Returns:
            category, confidence_label
        """

        name = (product.name or "").strip().lower()
        sub_category = (product.sub_category or "").strip().lower()
        company_category = (product.category or "").strip().lower()
        description = (product.description or "").strip().lower()
        bullets = (product.bullets or "").strip().lower()
        materials = (product.materials or "").strip().lower()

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

        # ========================================================
        # 1. OUTDOOR FURNITURE
        # ========================================================

        is_outdoor = (
            "outdoor" in text
            or "patio" in text
            or "garden" in text
        )

        if is_outdoor:

            # ----------------------------------------------------
            # Outdoor Loveseat
            # ----------------------------------------------------

            if "loveseat" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas > Loveseat Sofas",
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Sectional
            # ----------------------------------------------------

            if "sectional" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas > Sectional Sofas",
                        "Furniture > Outdoor Furniture > Outdoor Sectional Sofa Units",
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Sofa
            # ----------------------------------------------------

            if "sofa" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Sofas",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Armchair
            # ----------------------------------------------------

            if "armchair" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chairs > Armchairs",
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chairs",
                        "Furniture > Outdoor Furniture > Outdoor Seating",
                        "Furniture > Chairs",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Chair
            # ----------------------------------------------------

            if (
                "outdoor chair" in name
                or "patio chair" in name
                or "garden chair" in name
            ):
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chairs",
                        "Furniture > Outdoor Furniture > Outdoor Seating",
                        "Furniture > Chairs",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Ottoman
            # ----------------------------------------------------

            if "ottoman" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Ottomans",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Chaise
            # ----------------------------------------------------

            if "chaise" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Seating > Outdoor Chaises",
                        "Furniture > Outdoor Furniture > Outdoor Seating",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Dining Set
            # ----------------------------------------------------

            if (
                "dining set" in name
                or "piece outdoor" in name
                or "outdoor patio" in name and "set" in name
            ):
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Dining Sets",
                        "Furniture > Outdoor Furniture > Outdoor Seating",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Bar Table
            # ----------------------------------------------------

            if (
                "outdoor bar table" in name
                or "patio bar table" in name
            ):
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Tables > Bar Tables",
                        "Furniture > Outdoor Furniture > Outdoor Tables",
                        "Furniture > Tables",
                        "Furniture > Outdoor Furniture",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Table
            # ----------------------------------------------------

            if (
                "outdoor table" in name
                or "patio table" in name
            ):
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture > Outdoor Tables",
                        "Furniture > Outdoor Furniture",
                        "Furniture > Tables",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Outdoor Furniture Set
            # ----------------------------------------------------

            if "set" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Outdoor Furniture",
                    ],
                    "MEDIUM",
                )

                if category:
                    return category, confidence

        # ========================================================
        # 2. SOFAS / LOVESEATS
        # ========================================================

        if (
            "sofa" in name
            or "loveseat" in name
            or "couch" in name
        ):

            # ----------------------------------------------------
            # Sectional
            # ----------------------------------------------------

            if "sectional" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Sofas > Sectional Sofas",
                        "Furniture > Sofas",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Loveseat
            # ----------------------------------------------------

            if "loveseat" in name:
                category, confidence = self.result(
                    [
                        "Furniture > Sofas > Loveseat Sofas",
                        "Furniture > Sofas",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Sofa Bed
            # ----------------------------------------------------

            if (
                "sofa bed" in name
                or "sleeper sofa" in name
            ):
                category, confidence = self.result(
                    [
                        "Furniture > Sofas > Sofa Beds",
                        "Furniture > Sofas",
                    ],
                    "HIGH",
                )

                if category:
                    return category, confidence

            # ----------------------------------------------------
            # Normal Sofa
            # ----------------------------------------------------

            category, confidence = self.result(
                [
                    "Furniture > Sofas",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 3. OTTOMANS
        # ========================================================

        if "ottoman" in name:

            category, confidence = self.result(
                [
                    "Furniture > Ottomans",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 4. OFFICE CHAIRS
        # ========================================================

        if (
            "office chair" in name
            or "desk chair" in name
            or "office chair" in sub_category
            or "office furniture" in company_category
        ):

            category, confidence = self.result(
                [
                    "Furniture > Office Furniture > Office Chairs",
                    "Furniture > Chairs",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 5. BAR STOOLS
        # ========================================================

        if (
            "bar stool" in name
            or "barstool" in name
            or "counter stool" in name
            or "counter stool" in sub_category
            or "bar and counter stools" in sub_category
        ):

            category, confidence = self.result(
                [
                    "Furniture > Chairs > Table & Bar Stools > Bar Stools",
                    "Furniture > Chairs > Table & Bar Stools",
                    "Furniture > Chairs",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 6. STOOLS
        # ========================================================

        if (
            "stool" in name
            or "stools" in sub_category
        ):

            category, confidence = self.result(
                [
                    "Furniture > Chairs > Table & Bar Stools > Bar Stools",
                    "Furniture > Chairs > Table & Bar Stools",
                    "Furniture > Chairs",
                ],
                "MEDIUM",
            )

            if category:
                return category, confidence

        # ========================================================
        # 7. ARMCHAIRS
        # ========================================================

        if "armchair" in name:

            category, confidence = self.result(
                [
                    "Furniture > Chairs > Armchairs",
                    "Furniture > Chairs & Armchairs",
                    "Furniture > Chairs",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 8. DINING / SIDE / ACCENT CHAIRS
        # ========================================================

        if (
            "side chair" in name
            or "dining chair" in name
            or "accent chair" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Chairs",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 9. GENERAL CHAIRS
        # ========================================================

        if (
            "chair" in name
            or "chair" in sub_category
        ):

            category, confidence = self.result(
                [
                    "Furniture > Chairs",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 10. DINING TABLES
        # ========================================================

        if (
            "dining table" in name
            or "dining tables" in sub_category
            or "bar and dining tables" in sub_category
        ):

            category, confidence = self.result(
                [
                    "Furniture > Tables",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 11. COFFEE TABLES
        # ========================================================

        if "coffee table" in name:

            category, confidence = self.result(
                [
                    "Furniture > Tables",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 12. SIDE TABLES
        # ========================================================

        if (
            "side table" in name
            or "end table" in name
            or "accent table" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Tables",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 13. GENERAL TABLES
        # ========================================================

        if (
            "table" in name
            or "tables" in sub_category
            or "tables" in company_category
        ):

            category, confidence = self.result(
                [
                    "Furniture > Tables",
                ],
                "MEDIUM",
            )

            if category:
                return category, confidence

        # ========================================================
        # 14. PENCIL / PEN HOLDERS
        # ========================================================

        if (
            "pencil holder" in name
            or "pen holder" in name
            or "pencil cup" in name
        ):

            category, confidence = self.result(
                [
                    "Office Supplies > Desk Accessories",
                    "Office Supplies",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 15. TRASH / WASTE BINS
        # ========================================================

        if (
            "trash bin" in name
            or "waste bin" in name
            or "garbage bin" in name
            or "trash can" in name
            or "wastebasket" in name
            or "waste basket" in name
            or "garbage can" in name
            or "litter bin" in name
        ):

            category, confidence = self.result(
                [
                    "Home & Garden > Household Supplies > Waste Containment > Trash Cans & Wastebaskets > Trash Cans",
                    "Home & Garden > Household Supplies > Waste Containment > Trash Cans & Wastebaskets",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 16. CHANDELIERS
        # ========================================================

        if "chandelier" in name:

            category, confidence = self.result(
                [
                    "Home & Garden > Lighting > Light Fixtures > Chandeliers",
                    "Home & Garden > Lighting > Light Fixtures",
                    "Home & Garden > Lighting",
                    "Lighting > Ceiling Lamps",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 17. CEILING LIGHTS
        # ========================================================

        if (
            "ceiling fixture" in name
            or "ceiling light" in name
            or "ceiling lamp" in name
        ):

            category, confidence = self.result(
                [
                    "Home & Garden > Lighting > Light Fixtures > Ceiling Lights",
                    "Home & Garden > Lighting > Light Fixtures",
                    "Home & Garden > Lighting",
                    "Lighting > Ceiling Lamps",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 18. LIGHTING
        # ========================================================

        if (
            "lighting" in text
            or "lamp" in name
            or "fixture" in name
            or "chandelier" in text
        ):

            category, confidence = self.result(
                [
                    "Home & Garden > Lighting",
                    "Lighting",
                ],
                "MEDIUM",
            )

            if category:
                return category, confidence

        # ========================================================
        # 19. DESKS
        # ========================================================

        if "desk" in name:

            category, confidence = self.result(
                [
                    "Furniture > Desks",
                    "Furniture > Tables",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 20. BOOKCASES / SHELVING
        # ========================================================

        if (
            "bookcase" in name
            or "bookshelf" in name
            or "shelf" in name
            or "shelving" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Storage Furniture > Bookcases & Shelving",
                    "Furniture > Storage Furniture",
                    "Furniture",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 21. CABINETS
        # ========================================================

        if (
            "cabinet" in name
            or "credenza" in name
            or "sideboard" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Storage Furniture > Cabinets",
                    "Furniture > Storage Furniture",
                    "Furniture",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 22. BEDS
        # ========================================================

        if (
            "bed" in name
            or "bed frame" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Beds & Accessories > Beds",
                    "Furniture > Beds",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 23. NIGHTSTANDS
        # ========================================================

        if (
            "nightstand" in name
            or "night stand" in name
            or "bedside table" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Tables",
                    "Furniture",
                ],
                "MEDIUM",
            )

            if category:
                return category, confidence

        # ========================================================
        # 24. DRESSERS
        # ========================================================

        if (
            "dresser" in name
            or "chest of drawers" in name
            or "drawer chest" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Bedroom Furniture > Dressers",
                    "Furniture > Bedroom Furniture",
                    "Furniture",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 25. MIRRORS
        # ========================================================

        if "mirror" in name:

            category, confidence = self.result(
                [
                    "Home & Garden > Decor > Mirrors",
                    "Home & Garden > Decor",
                    "Home & Garden",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 26. RUGS
        # ========================================================

        if (
            "rug" in name
            or "area rug" in name
            or "carpet" in name
        ):

            category, confidence = self.result(
                [
                    "Home & Garden > Decor > Rugs",
                    "Home & Garden > Decor",
                    "Home & Garden",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 27. FILING / OFFICE STORAGE
        # ========================================================

        if (
            "filing cabinet" in name
            or "file cabinet" in name
            or "office storage" in name
        ):

            category, confidence = self.result(
                [
                    "Furniture > Office Furniture > Office Storage",
                    "Furniture > Office Furniture",
                    "Furniture",
                ],
                "HIGH",
            )

            if category:
                return category, confidence

        # ========================================================
        # 28. FALLBACK USING COMPANY CATEGORY
        # ========================================================

        if "living room" in company_category:

            if "sofa" in sub_category:
                category, confidence = self.result(
                    [
                        "Furniture > Sofas",
                    ],
                    "MEDIUM",
                )

                if category:
                    return category, confidence

            if "chair" in sub_category:
                category, confidence = self.result(
                    [
                        "Furniture > Chairs",
                    ],
                    "MEDIUM",
                )

                if category:
                    return category, confidence

            if "table" in sub_category:
                category, confidence = self.result(
                    [
                        "Furniture > Tables",
                    ],
                    "MEDIUM",
                )

                if category:
                    return category, confidence

        # ========================================================
        # 29. FALLBACK
        # ========================================================

        return None, "LOW"

    # ============================================================
    # ATTRIBUTES
    # ============================================================

    def build_attributes(self, product):
        """
        Build basic product attributes for ClassificationResult.
        """

        attributes = {}

        fields = {
            "brand": getattr(product, "brand", None),
            "materials": getattr(product, "materials", None),
            "color": getattr(product, "product_color", None),
            "product_weight": getattr(product, "product_weight", None),
            "product_dimensions": getattr(
                product,
                "product_dimensions",
                None,
            ),
            "assembly_required": getattr(
                product,
                "assembly_required",
                None,
            ),
            "is_set": getattr(product, "is_set", None),
            "stackable": getattr(product, "stackable", None),
            "country_of_origin": getattr(
                product,
                "country_of_origin",
                None,
            ),
        }

        for key, value in fields.items():

            if value is None:
                continue

            if value == "":
                continue

            attributes[key] = value

        return attributes

    # ============================================================
    # SAVE RESULT
    # ============================================================

    def save_result(
        self,
        product,
        category,
        confidence_label,
    ):
        """
        Save classification safely.

        IMPORTANT:
        ClassificationResult.confidence is a DecimalField,
        therefore we store 0.95 / 0.75 / 0.25,
        NOT "HIGH" / "MEDIUM" / "LOW".
        """

        confidence_value = self.CONFIDENCE_VALUES.get(
            confidence_label,
            self.CONFIDENCE_VALUES["LOW"],
        )

        attributes = self.build_attributes(product)

        manual_review = (
            category is None
            or confidence_label == "LOW"
        )

        defaults = {
            "category": category,
            "confidence": confidence_value,
            "attributes": attributes,
            "alternative_categories": [],
            "manual_review": manual_review,
            "processed_at": timezone.now(),
        }

        # --------------------------------------------------------
        # Add status only if the model contains the field.
        # --------------------------------------------------------

        field_names = {
            field.name
            for field in ClassificationResult._meta.fields
        }

        if "status" in field_names:

            if category:
                defaults["status"] = "classified"
            else:
                defaults["status"] = "no_match"

        # --------------------------------------------------------
        # Error message
        # --------------------------------------------------------

        if "error_message" in field_names:
            defaults["error_message"] = ""

        result, created = (
            ClassificationResult.objects.update_or_create(
                product=product,
                defaults=defaults,
            )
        )

        return result, created

    # ============================================================
    # HANDLE
    # ============================================================

    def handle(self, *args, **options):

        self.stdout.write("")
        self.stdout.write("=" * 90)
        self.stdout.write("SHOPIFY PRODUCT CLASSIFICATION")
        self.stdout.write("=" * 90)

        products = Product.objects.all()

        total_products = products.count()

        self.stdout.write(
            f"PRODUCTS FOUND: {total_products}"
        )

        if total_products == 0:

            self.stdout.write(
                self.style.WARNING(
                    "No products found."
                )
            )

            return

        classified_count = 0
        created_count = 0
        updated_count = 0
        no_match_count = 0
        error_count = 0

        # --------------------------------------------------------
        # Process in batches
        # --------------------------------------------------------

        batch_size = 100

        for start in range(
            0,
            total_products,
            batch_size,
        ):

            batch = products.select_related().order_by("id")[
                start:start + batch_size
            ]

            for product in batch:

                try:

                    category, confidence = (
                        self.classify_product(product)
                    )

                    result, created = self.save_result(
                        product=product,
                        category=category,
                        confidence_label=confidence,
                    )

                    if created:
                        created_count += 1
                    else:
                        updated_count += 1

                    if category:

                        classified_count += 1

                        self.stdout.write(
                            f"PRODUCT {product.id}: "
                            f"{product.name}"
                        )

                        self.stdout.write(
                            f"SHOPIFY: "
                            f"{category.full_path}"
                        )

                        self.stdout.write(
                            f"CONFIDENCE: {confidence}"
                        )

                    else:

                        no_match_count += 1

                        self.stdout.write(
                            f"PRODUCT {product.id}: "
                            f"{product.name}"
                        )

                        self.stdout.write(
                            "SHOPIFY: NO MATCH"
                        )

                        self.stdout.write(
                            "CONFIDENCE: LOW"
                        )

                except Exception as exc:

                    error_count += 1

                    self.stdout.write(
                        self.style.ERROR(
                            f"ERROR PRODUCT {product.id}: "
                            f"{product.name}"
                        )
                    )

                    self.stdout.write(
                        self.style.ERROR(
                            str(exc)
                        )
                    )

                    # ------------------------------------------------
                    # Try to store the error without stopping the
                    # complete batch.
                    # ------------------------------------------------

                    try:

                        field_names = {
                            field.name
                            for field in (
                                ClassificationResult
                                ._meta.fields
                            )
                        }

                        defaults = {
                            "confidence": Decimal("0.00"),
                            "manual_review": True,
                            "processed_at": timezone.now(),
                        }

                        if "attributes" in field_names:
                            defaults["attributes"] = {}

                        if "alternative_categories" in field_names:
                            defaults[
                                "alternative_categories"
                            ] = []

                        if "error_message" in field_names:
                            defaults[
                                "error_message"
                            ] = str(exc)[:1000]

                        if "status" in field_names:
                            defaults["status"] = "error"

                        ClassificationResult.objects.update_or_create(
                            product=product,
                            defaults=defaults,
                        )

                    except Exception as save_error:

                        self.stdout.write(
                            self.style.ERROR(
                                "Could not save error result: "
                                f"{save_error}"
                            )
                        )

        # ========================================================
        # FINAL REPORT
        # ========================================================

        self.stdout.write("")
        self.stdout.write("=" * 90)
        self.stdout.write("CLASSIFICATION COMPLETE")
        self.stdout.write("=" * 90)

        self.stdout.write(
            f"TOTAL PRODUCTS: {total_products}"
        )

        self.stdout.write(
            f"CLASSIFIED: {classified_count}"
        )

        self.stdout.write(
            f"CREATED RESULTS: {created_count}"
        )

        self.stdout.write(
            f"UPDATED RESULTS: {updated_count}"
        )

        self.stdout.write(
            f"NO MATCH: {no_match_count}"
        )

        self.stdout.write(
            f"ERRORS: {error_count}"
        )

        self.stdout.write("=" * 90)