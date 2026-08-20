import pandas as pd

from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Product


# =========================================================
# HELPER
# =========================================================

def clean_value(value):
    """
    Convert Excel values safely into strings.
    """
    if pd.isna(value):
        return ""

    return str(value).strip()


# =========================================================
# PRODUCT LIST / HOME PAGE
# =========================================================

def product_list(request):
    """
    Main website page.

    Features:
    - Product listing
    - Search
    - Company category filtering
    - Product images
    - Pagination
    """

    search_query = request.GET.get("search", "").strip()
    selected_category = request.GET.get("category", "").strip()

    # -----------------------------------------------------
    # ALL PRODUCTS
    # -----------------------------------------------------

    products = Product.objects.all().order_by("id")

    # -----------------------------------------------------
    # SEARCH
    # -----------------------------------------------------

    if search_query:

        products = products.filter(
            Q(name__icontains=search_query)
            | Q(product_number__icontains=search_query)
            | Q(model_number__icontains=search_query)
            | Q(category__icontains=search_query)
            | Q(sub_category__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(materials__icontains=search_query)
            | Q(collection_name__icontains=search_query)
            | Q(product_color__icontains=search_query)
        )

    # -----------------------------------------------------
    # CATEGORY FILTER
    # -----------------------------------------------------

    if selected_category:

        products = products.filter(
            category=selected_category
        )

    # -----------------------------------------------------
    # CATEGORY LIST
    #
    # This gets all unique company categories from
    # the Product table.
    # -----------------------------------------------------

    categories = (
        Product.objects
        .exclude(category__isnull=True)
        .exclude(category__exact="")
        .values_list("category", flat=True)
        .distinct()
        .order_by("category")
    )

    # -----------------------------------------------------
    # PAGINATION
    # -----------------------------------------------------

    paginator = Paginator(
        products,
        24
    )

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(
        page_number
    )

    # -----------------------------------------------------
    # CONTEXT
    # -----------------------------------------------------

    context = {

        "page_obj": page_obj,

        "products": page_obj.object_list,

        "search_query": search_query,

        # Kept for compatibility with older template code
        "search": search_query,

        "selected_category": selected_category,

        "categories": categories,

        "total_products": products.count(),
    }

    return render(
        request,
        "products/product_list.html",
        context
    )


# =========================================================
# PRODUCT DETAIL PAGE
# =========================================================

def product_detail(request, product_id):
    """
    Shows the complete information for one product.
    """

    product = get_object_or_404(
        Product,
        id=product_id
    )

    # -----------------------------------------------------
    # GET CLASSIFICATION RESULT
    # -----------------------------------------------------

    classification = None

    try:

        classification = (
            product.classificationresult_set
            .order_by("-created_at")
            .first()
        )

    except Exception:

        classification = None

    # -----------------------------------------------------
    # CONTEXT
    # -----------------------------------------------------

    context = {

        "product": product,

        "classification": classification,
    }

    return render(
        request,
        "products/product_detail.html",
        context
    )


# =========================================================
# EXCEL PRODUCT UPLOAD
# =========================================================

def upload_products(request):

    # -----------------------------------------------------
    # ONLY PROCESS POST REQUEST
    # -----------------------------------------------------

    if request.method == "POST":

        excel_file = request.FILES.get(
            "excel_file"
        )

        # -------------------------------------------------
        # CHECK FILE
        # -------------------------------------------------

        if not excel_file:

            return render(
                request,
                "products/upload.html",
                {
                    "message":
                        "Please select an Excel file."
                }
            )

        try:

            # ---------------------------------------------
            # READ EXCEL
            # ---------------------------------------------

            df = pd.read_excel(
                excel_file
            )

            # ---------------------------------------------
            # EXISTING PRODUCTS
            # ---------------------------------------------

            existing_products = (
                Product.objects.values(
                    "product_number",
                    "model_number",
                    "name",
                )
            )

            existing_keys = set()

            for product in existing_products:

                product_number = clean_value(
                    product["product_number"]
                )

                model_number = clean_value(
                    product["model_number"]
                )

                name = clean_value(
                    product["name"]
                )

                # -----------------------------------------
                # PRODUCT NUMBER
                # -----------------------------------------

                if product_number:

                    existing_keys.add(
                        (
                            "product_number",
                            product_number
                        )
                    )

                # -----------------------------------------
                # FALLBACK
                # -----------------------------------------

                else:

                    existing_keys.add(
                        (
                            "fallback",
                            model_number,
                            name
                        )
                    )

            # ---------------------------------------------
            # PRODUCTS TO CREATE
            # ---------------------------------------------

            products_to_create = []

            # ---------------------------------------------
            # PROCESS EXCEL ROWS
            # ---------------------------------------------

            for _, row in df.iterrows():

                # -----------------------------------------
                # BASIC INFORMATION
                # -----------------------------------------

                product_number = clean_value(
                    row.get(
                        "Product Number",
                        ""
                    )
                )

                model_number = clean_value(
                    row.get(
                        "Model Number",
                        ""
                    )
                )

                name = clean_value(
                    row.get(
                        "Product Name",
                        ""
                    )
                )

                # Ignore rows without product name
                if not name:
                    continue

                # -----------------------------------------
                # DESCRIPTION
                # -----------------------------------------

                description = clean_value(
                    row.get(
                        "Product Description",
                        ""
                    )
                )

                # -----------------------------------------
                # CATEGORY
                # -----------------------------------------

                category = clean_value(
                    row.get(
                        "Product Category",
                        ""
                    )
                )

                sub_category = clean_value(
                    row.get(
                        "Product Sub Category",
                        ""
                    )
                )

                # -----------------------------------------
                # COLLECTION
                # -----------------------------------------

                collection_name = clean_value(
                    row.get(
                        "Collection Name",
                        ""
                    )
                )

                color_collection = clean_value(
                    row.get(
                        "Color Collection",
                        ""
                    )
                )

                product_color = clean_value(
                    row.get(
                        "Product Color",
                        ""
                    )
                )

                # -----------------------------------------
                # PRODUCT CONTENT
                # -----------------------------------------

                bullets = clean_value(
                    row.get(
                        "Bullets",
                        ""
                    )
                )

                set_includes = clean_value(
                    row.get(
                        "Set Includes",
                        ""
                    )
                )

                # -----------------------------------------
                # PRODUCT SPECIFICATIONS
                # -----------------------------------------

                product_weight = clean_value(
                    row.get(
                        "Product Weight",
                        ""
                    )
                )

                materials = clean_value(
                    row.get(
                        "Materials",
                        ""
                    )
                )

                product_dimensions = clean_value(
                    row.get(
                        "Product Dimensions",
                        ""
                    )
                )

                assembly_required = clean_value(
                    row.get(
                        "Assembly Required",
                        ""
                    )
                )

                is_set = clean_value(
                    row.get(
                        "Is a Set",
                        ""
                    )
                )

                stackable = clean_value(
                    row.get(
                        "Stackable",
                        ""
                    )
                )

                country_of_origin = clean_value(
                    row.get(
                        "Country Of Origin",
                        ""
                    )
                )

                # -----------------------------------------
                # PRICE
                # -----------------------------------------

                item_cost = clean_value(
                    row.get(
                        "Item Cost",
                        ""
                    )
                )

                map_price = clean_value(
                    row.get(
                        "MAP",
                        ""
                    )
                )

                msrp = clean_value(
                    row.get(
                        "MSRP",
                        ""
                    )
                )

                # -----------------------------------------
                # SHIPPING
                # -----------------------------------------

                shipping_method = clean_value(
                    row.get(
                        "Shipping Method",
                        ""
                    )
                )

                total_box_count = clean_value(
                    row.get(
                        "Total Box Count",
                        ""
                    )
                )

                pallet_count = clean_value(
                    row.get(
                        "Pallet Count",
                        ""
                    )
                )

                shipping_weight = clean_value(
                    row.get(
                        "Shipping Weight",
                        ""
                    )
                )

                total_cbm = clean_value(
                    row.get(
                        "Total CBM",
                        ""
                    )
                )

                package_dimensions = clean_value(
                    row.get(
                        "Package Dimensions",
                        ""
                    )
                )

                # -----------------------------------------
                # PRODUCT URL
                # -----------------------------------------

                product_url = clean_value(
                    row.get(
                        "Product URL",
                        ""
                    )
                )

                # -----------------------------------------
                # IMAGES
                #
                # Supports Image 1 through Image 20.
                # -----------------------------------------

                image_values = {}

                for image_number in range(1, 21):

                    excel_column = (
                        f"Image {image_number}"
                    )

                    model_field = (
                        f"image_{image_number}"
                    )

                    image_values[
                        model_field
                    ] = clean_value(
                        row.get(
                            excel_column,
                            ""
                        )
                    )

                # -----------------------------------------
                # DUPLICATE CHECK
                # -----------------------------------------

                if product_number:

                    key = (
                        "product_number",
                        product_number
                    )

                else:

                    key = (
                        "fallback",
                        model_number,
                        name
                    )

                if key in existing_keys:

                    continue

                # Add immediately so duplicates
                # within the same Excel file are also
                # ignored.

                existing_keys.add(
                    key
                )

                # -----------------------------------------
                # CREATE PRODUCT OBJECT
                # -----------------------------------------

                product = Product(

                    product_number=product_number,

                    model_number=model_number,

                    name=name,

                    description=description,

                    bullets=bullets,

                    set_includes=set_includes,

                    category=category,

                    sub_category=sub_category,

                    collection_name=collection_name,

                    color_collection=color_collection,

                    product_color=product_color,

                    materials=materials,

                    product_weight=product_weight,

                    product_dimensions=product_dimensions,

                    assembly_required=assembly_required,

                    is_set=is_set,

                    stackable=stackable,

                    country_of_origin=country_of_origin,

                    item_cost=item_cost,

                    map_price=map_price,

                    msrp=msrp,

                    shipping_method=shipping_method,

                    total_box_count=total_box_count,

                    pallet_count=pallet_count,

                    shipping_weight=shipping_weight,

                    total_cbm=total_cbm,

                    package_dimensions=package_dimensions,

                    product_url=product_url,

                    **image_values

                )

                products_to_create.append(
                    product
                )

            # ---------------------------------------------
            # BULK INSERT
            # ---------------------------------------------

            Product.objects.bulk_create(
                products_to_create,
                batch_size=500
            )

            # ---------------------------------------------
            # SUCCESS MESSAGE
            # ---------------------------------------------

            return render(
                request,
                "products/upload.html",
                {
                    "message": (
                        f"{len(products_to_create)} "
                        "new products uploaded "
                        "successfully!"
                    )
                }
            )

        # -------------------------------------------------
        # ERROR
        # -------------------------------------------------

        except Exception as e:

            return render(
                request,
                "products/upload.html",
                {
                    "message":
                        f"Upload failed: {str(e)}"
                }
            )

    # -----------------------------------------------------
    # NORMAL UPLOAD PAGE
    # -----------------------------------------------------

    return render(
        request,
        "products/upload.html"
    )