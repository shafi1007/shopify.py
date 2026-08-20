import json
import urllib.request

from django.core.management.base import BaseCommand
from products.models import ShopifyCategory


TAXONOMY_URL = (
    "https://raw.githubusercontent.com/Shopify/product-taxonomy/main/"
    "dist/en/categories.json"
)


class Command(BaseCommand):
    help = "Import Shopify product taxonomy categories"

    def handle(self, *args, **options):

        self.stdout.write(
            self.style.WARNING(
                "Downloading Shopify taxonomy..."
            )
        )

        # ---------------------------------------------------------
        # Download Shopify taxonomy
        # ---------------------------------------------------------
        try:
            with urllib.request.urlopen(
                TAXONOMY_URL,
                timeout=60
            ) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

        except Exception as error:

            self.stdout.write(
                self.style.ERROR(
                    f"Could not download Shopify taxonomy: {error}"
                )
            )

            return

        version = data.get(
            "version",
            "unknown"
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Shopify taxonomy downloaded: {version}"
            )
        )

        # ---------------------------------------------------------
        # Get all verticals
        # ---------------------------------------------------------
        verticals = data.get(
            "verticals",
            []
        )

        if not isinstance(verticals, list):

            self.stdout.write(
                self.style.ERROR(
                    "Invalid taxonomy format: "
                    "verticals is not a list."
                )
            )

            return

        # ---------------------------------------------------------
        # Collect all categories
        # ---------------------------------------------------------
        categories = []

        for vertical in verticals:

            vertical_categories = vertical.get(
                "categories",
                []
            )

            if isinstance(
                vertical_categories,
                list
            ):
                categories.extend(
                    vertical_categories
                )

        self.stdout.write(
            f"Found {len(categories)} Shopify categories."
        )

        # ---------------------------------------------------------
        # PASS 1
        #
        # Create/update all categories first.
        # Do NOT set the parent yet.
        # ---------------------------------------------------------
        category_objects = {}

        created_count = 0
        updated_count = 0

        for category_data in categories:

            shopify_id = category_data.get(
                "id"
            )

            if not shopify_id:
                continue

            name = category_data.get(
                "name",
                ""
            )

            full_path = category_data.get(
                "full_name",
                name
            )

            attributes = category_data.get(
                "attributes",
                []
            )

            category, created = (
                ShopifyCategory.objects.update_or_create(
                    shopify_id=shopify_id,
                    defaults={
                        "name": name,
                        "full_path": full_path,
                        "attributes": attributes,
                    }
                )
            )

            category_objects[shopify_id] = category

            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            f"Created: {created_count}"
        )

        self.stdout.write(
            f"Updated: {updated_count}"
        )

        # ---------------------------------------------------------
        # PASS 2
        #
        # Connect every category to its parent.
        # ---------------------------------------------------------
        parent_count = 0
        missing_parent_count = 0
        root_count = 0

        for category_data in categories:

            shopify_id = category_data.get(
                "id"
            )

            if not shopify_id:
                continue

            category = category_objects.get(
                shopify_id
            )

            if category is None:
                continue

            parent_id = category_data.get(
                "parent_id"
            )

            # Root category
            if not parent_id:

                if category.parent_id is not None:
                    category.parent = None
                    category.save(
                        update_fields=["parent"]
                    )

                root_count += 1
                continue

            # Find parent
            parent = category_objects.get(
                parent_id
            )

            if parent is None:

                missing_parent_count += 1

                self.stdout.write(
                    self.style.WARNING(
                        f"Parent not found for: "
                        f"{category.name}"
                    )
                )

                continue

            # Set correct parent
            if category.parent_id != parent.id:

                category.parent = parent

                category.save(
                    update_fields=["parent"]
                )

            parent_count += 1

        # ---------------------------------------------------------
        # Final statistics
        # ---------------------------------------------------------
        total_categories = (
            ShopifyCategory.objects.count()
        )

        self.stdout.write("")

        self.stdout.write(
            self.style.SUCCESS(
                "Shopify taxonomy import completed!"
            )
        )

        self.stdout.write(
            f"Created: {created_count}"
        )

        self.stdout.write(
            f"Updated: {updated_count}"
        )

        self.stdout.write(
            f"Root categories: {root_count}"
        )

        self.stdout.write(
            f"Parent relationships: {parent_count}"
        )

        self.stdout.write(
            f"Missing parents: {missing_parent_count}"
        )

        self.stdout.write(
            f"Total categories in database: "
            f"{total_categories}"
        )