# Import required libraries
import pandas as pd
import numpy as np
from pathlib import Path

# Set random seed for reproducibility
np.random.seed(42)

# Define project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"

# Create raw data directory if it does not exist
RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)

print("Data generation environment is ready.")
print(f"Raw data will be saved in: {RAW_DATA_PATH}")


# ------------------------------------------
# 1. GENERATE SUPPLIER DATASET
# ------------------------------------------

suppliers = [
    {
        "supplier_id": "SUP001",
        "supplier_name": "PrimeSource Ventures",
        "city": "Lagos",
        "promised_lead_time_days": 5,
        "is_active": True
    },
    {
        "supplier_id": "SUP002",
        "supplier_name": "Apex Industrial Supplies",
        "city": "Ibadan",
        "promised_lead_time_days": 7,
        "is_active": True
    },
    {
        "supplier_id": "SUP003",
        "supplier_name": "Sterling Procurement Services",
        "city": "Ogun",
        "promised_lead_time_days": 6,
        "is_active": True
    },
    {
        "supplier_id": "SUP004",
        "supplier_name": "Meridian Technical Supplies",
        "city": "Port Harcourt",
        "promised_lead_time_days": 8,
        "is_active": True
    },
    {
        "supplier_id": "SUP005",
        "supplier_name": "BluePeak Enterprises",
        "city": "Kano",
        "promised_lead_time_days": 10,
        "is_active": True
    },
    {
        "supplier_id": "SUP006",
        "supplier_name": "Crestline Materials",
        "city": "Lagos",
        "promised_lead_time_days": 5,
        "is_active": True
    },
    {
        "supplier_id": "SUP007",
        "supplier_name": "Oakbridge Industrial Solutions",
        "city": "Abuja",
        "promised_lead_time_days": 7,
        "is_active": True
    },
    {
        "supplier_id": "SUP008",
        "supplier_name": "Vertex Supply Partners",
        "city": "Ibadan",
        "promised_lead_time_days": 6,
        "is_active": True
    }
]

# Convert supplier records into a DataFrame
suppliers_df = pd.DataFrame(suppliers)

# Save supplier dataset as CSV
suppliers_df.to_csv(
    RAW_DATA_PATH / "suppliers.csv",
    index=False
)

# Display the generated supplier dataset
print("\nSupplier dataset generated successfully.")
print(suppliers_df)
print(f"\nTotal suppliers: {len(suppliers_df)}")


# Define product records
products = [
    # Electrical Materials
    {
        "product_id": "PRD001",
        "product_name": "Armoured Electrical Cable",
        "category": "Electrical Materials",
        "specification": "Copper, XLPE/SWA/PVC, 4-core, 16mm2",
        "unit": "Metre",
        "standard_cost": 18500
    },
    {
        "product_id": "PRD002",
        "product_name": "Electrical Cable",
        "category": "Electrical Materials",
        "specification": "Copper, PVC insulated, 2.5mm2",
        "unit": "Metre",
        "standard_cost": 1200
    },
    {
        "product_id": "PRD003",
        "product_name": "Cable Gland",
        "category": "Electrical Materials",
        "specification": "Double compression, brass, 25mm",
        "unit": "Piece",
        "standard_cost": 8500
    },
    {
        "product_id": "PRD004",
        "product_name": "Cable Tray",
        "category": "Electrical Materials",
        "specification": "Hot-dip galvanised, 300mm x 50mm",
        "unit": "3-metre length",
        "standard_cost": 32000
    },
    {
        "product_id": "PRD005",
        "product_name": "Industrial Circuit Breaker",
        "category": "Electrical Materials",
        "specification": "3-pole, 100A, 415V",
        "unit": "Piece",
        "standard_cost": 85000
    },
    {
        "product_id": "PRD006",
        "product_name": "Industrial Junction Box",
        "category": "Electrical Materials",
        "specification": "Weatherproof, IP66, aluminium",
        "unit": "Piece",
        "standard_cost": 48000
    },

    # Safety Equipment and PPE
    {
        "product_id": "PRD007",
        "product_name": "Safety Helmet",
        "category": "Safety Equipment and PPE",
        "specification": "Industrial hard hat, adjustable suspension",
        "unit": "Piece",
        "standard_cost": 18000
    },
    {
        "product_id": "PRD008",
        "product_name": "Safety Boots",
        "category": "Safety Equipment and PPE",
        "specification": "Steel toe cap, oil-resistant sole",
        "unit": "Pair",
        "standard_cost": 45000
    },
    {
        "product_id": "PRD009",
        "product_name": "Protective Coveralls",
        "category": "Safety Equipment and PPE",
        "specification": "Flame-resistant industrial coverall",
        "unit": "Piece",
        "standard_cost": 65000
    },
    {
        "product_id": "PRD010",
        "product_name": "Safety Gloves",
        "category": "Safety Equipment and PPE",
        "specification": "Cut-resistant industrial gloves",
        "unit": "Pair",
        "standard_cost": 12000
    },
    {
        "product_id": "PRD011",
        "product_name": "Safety Goggles",
        "category": "Safety Equipment and PPE",
        "specification": "Impact-resistant, anti-fog",
        "unit": "Piece",
        "standard_cost": 9500
    },

    # Steel and Iron Materials
    {
        "product_id": "PRD012",
        "product_name": "Carbon Steel Pipe",
        "category": "Steel and Iron Materials",
        "specification": "API 5L Grade B, 4-inch, Schedule 40",
        "unit": "6-metre length",
        "standard_cost": 285000
    },
    {
        "product_id": "PRD013",
        "product_name": "Carbon Steel Pipe",
        "category": "Steel and Iron Materials",
        "specification": "API 5L Grade B, 6-inch, Schedule 40",
        "unit": "6-metre length",
        "standard_cost": 420000
    },
    {
        "product_id": "PRD014",
        "product_name": "Steel Plate",
        "category": "Steel and Iron Materials",
        "specification": "ASTM A36, 10mm, 1.5m x 6m",
        "unit": "Sheet",
        "standard_cost": 680000
    },
    {
        "product_id": "PRD015",
        "product_name": "Steel Plate",
        "category": "Steel and Iron Materials",
        "specification": "ASTM A36, 6mm, 1.5m x 6m",
        "unit": "Sheet",
        "standard_cost": 410000
    },
    {
        "product_id": "PRD016",
        "product_name": "Mild Steel Angle Bar",
        "category": "Steel and Iron Materials",
        "specification": "50mm x 50mm x 5mm",
        "unit": "6-metre length",
        "standard_cost": 48000
    },
    {
        "product_id": "PRD017",
        "product_name": "Mild Steel Flat Bar",
        "category": "Steel and Iron Materials",
        "specification": "50mm x 6mm",
        "unit": "6-metre length",
        "standard_cost": 35000
    },
    {
        "product_id": "PRD018",
        "product_name": "Mild Steel Channel",
        "category": "Steel and Iron Materials",
        "specification": "100mm standard section",
        "unit": "6-metre length",
        "standard_cost": 95000
    },

    # Welding and Fabrication Consumables
    {
        "product_id": "PRD019",
        "product_name": "Welding Electrodes",
        "category": "Welding and Fabrication Consumables",
        "specification": "AWS E6013, 3.2mm",
        "unit": "Kilogram",
        "standard_cost": 8500
    },
    {
        "product_id": "PRD020",
        "product_name": "Welding Electrodes",
        "category": "Welding and Fabrication Consumables",
        "specification": "AWS E7018, 3.2mm",
        "unit": "Kilogram",
        "standard_cost": 12500
    },
    {
        "product_id": "PRD021",
        "product_name": "MIG Welding Wire",
        "category": "Welding and Fabrication Consumables",
        "specification": "ER70S-6, 1.0mm",
        "unit": "Kilogram",
        "standard_cost": 15000
    },
    {
        "product_id": "PRD022",
        "product_name": "Grinding Disc",
        "category": "Welding and Fabrication Consumables",
        "specification": "115mm x 6mm",
        "unit": "Piece",
        "standard_cost": 3500
    },
    {
        "product_id": "PRD023",
        "product_name": "Cutting Disc",
        "category": "Welding and Fabrication Consumables",
        "specification": "115mm x 1.0mm",
        "unit": "Piece",
        "standard_cost": 2000
    },
    {
        "product_id": "PRD024",
        "product_name": "Welding Cable",
        "category": "Welding and Fabrication Consumables",
        "specification": "Heavy-duty flexible copper cable, 35mm2",
        "unit": "Metre",
        "standard_cost": 12000
    },

    # Mechanical and Piping Components
    {
        "product_id": "PRD025",
        "product_name": "Ball Valve",
        "category": "Mechanical and Piping Components",
        "specification": "4-inch, carbon steel, Class 150",
        "unit": "Piece",
        "standard_cost": 380000
    },
    {
        "product_id": "PRD026",
        "product_name": "Gate Valve",
        "category": "Mechanical and Piping Components",
        "specification": "4-inch, cast steel, Class 150",
        "unit": "Piece",
        "standard_cost": 450000
    },
    {
        "product_id": "PRD027",
        "product_name": "Weld Neck Flange",
        "category": "Mechanical and Piping Components",
        "specification": "4-inch, Class 150, ASTM A105",
        "unit": "Piece",
        "standard_cost": 95000
    },
    {
        "product_id": "PRD028",
        "product_name": "Spiral Wound Gasket",
        "category": "Mechanical and Piping Components",
        "specification": "4-inch, Class 150",
        "unit": "Piece",
        "standard_cost": 18000
    },
    {
        "product_id": "PRD029",
        "product_name": "Hexagonal Bolts and Nuts",
        "category": "Mechanical and Piping Components",
        "specification": "M16, high-tensile steel",
        "unit": "Set",
        "standard_cost": 4500
    },
    {
        "product_id": "PRD030",
        "product_name": "Pipe Elbow",
        "category": "Mechanical and Piping Components",
        "specification": "4-inch, 90-degree, carbon steel, Schedule 40",
        "unit": "Piece",
        "standard_cost": 42000
    }
]

# Convert product records into a DataFrame
products_df = pd.DataFrame(products)

# Save products dataset as CSV
products_df.to_csv(RAW_DATA_PATH / "products.csv", index=False)

# Display generated products
print("\nProducts dataset generated successfully.")
print(products_df.head())
print(f"\nTotal products generated: {len(products_df)}")

# Load existing supplier and product datasets
suppliers = pd.read_csv(RAW_DATA_PATH / "suppliers.csv")
products = pd.read_csv(RAW_DATA_PATH / "products.csv")

# Display supplier dataset information
print("\nSUPPLIER DATASET")
print(suppliers.head())
print("\nSupplier dataset shape:", suppliers.shape)
print("Supplier columns:", suppliers.columns.tolist())

# Display product dataset information
print("\nPRODUCT DATASET")
print(products.head())
print("\nProduct dataset shape:", products.shape)
print("Product columns:", products.columns.tolist())

# Validate supplier and product reference datasets

print("\nREFERENCE DATA VALIDATION")

print(
    "Duplicate supplier IDs:",
    suppliers["supplier_id"].duplicated().sum()
)

print(
    "Duplicate product IDs:",
    products["product_id"].duplicated().sum()
)

print(
    "Inactive suppliers:",
    (~suppliers["is_active"]).sum()
)

print(
    "Invalid product costs:",
    (products["standard_cost"] <= 0).sum()
)

print("\nProduct category distribution:")
print(products["category"].value_counts())

# Define supplier-product category eligibility

supplier_categories = {
    "SUP001": [
        "Electrical Materials",
        "Safety Equipment and PPE"
    ],

    "SUP002": [
        "Steel and Iron Materials",
        "Welding and Fabrication Consumables",
        "Mechanical and Piping Components"
    ],

    "SUP003": [
        "Electrical Materials",
        "Steel and Iron Materials",
        "Mechanical and Piping Components"
    ],

    "SUP004": [
        "Steel and Iron Materials",
        "Mechanical and Piping Components"
    ],

    "SUP005": [
        "Safety Equipment and PPE",
        "Welding and Fabrication Consumables"
    ],

    "SUP006": [
        "Electrical Materials",
        "Safety Equipment and PPE",
        "Mechanical and Piping Components"
    ],

    "SUP007": [
        "Steel and Iron Materials",
        "Welding and Fabrication Consumables",
        "Mechanical and Piping Components"
    ],

    "SUP008": [
        "Electrical Materials",
        "Safety Equipment and PPE",
        "Welding and Fabrication Consumables"
    ]
}

# Create eligible supplier-product combinations

eligible_combinations = []

for supplier_id, categories in supplier_categories.items():

    eligible_products = products[
        products["category"].isin(categories)
    ]

    for product_id in eligible_products["product_id"]:

        eligible_combinations.append({
            "supplier_id": supplier_id,
            "product_id": product_id
        })

eligible_combinations = pd.DataFrame(eligible_combinations)

# Validate supplier-product eligibility mapping

print("\nSUPPLIER-PRODUCT ELIGIBILITY VALIDATION")

print(
    "Total eligible supplier-product combinations:",
    len(eligible_combinations)
)

print("\nEligible products per supplier:")
print(
    eligible_combinations.groupby("supplier_id")["product_id"].nunique()
)

print("\nEligible suppliers per product:")
print(
    eligible_combinations.groupby("product_id")["supplier_id"].nunique()
)

print(
    "\nProducts with fewer than four eligible suppliers:",
    (
        eligible_combinations.groupby("product_id")["supplier_id"].nunique() < 4
    ).sum()
)

# Define target purchase order lines per supplier

supplier_targets = {
    "SUP001": 260,
    "SUP002": 280,
    "SUP003": 260,
    "SUP004": 220,
    "SUP005": 220,
    "SUP006": 280,
    "SUP007": 240,
    "SUP008": 240
}

# Set minimum transactions per eligible supplier-product combination

MIN_TRANSACTIONS = 10

# Create an empty list for transaction allocation

allocation_records = []

# Allocate transactions to each supplier

for supplier_id, target in supplier_targets.items():

    # Get products eligible for the current supplier

    supplier_products = eligible_combinations[
        eligible_combinations["supplier_id"] == supplier_id
    ]["product_id"].tolist()

    # Calculate minimum transactions required

    minimum_total = len(supplier_products) * MIN_TRANSACTIONS

    # Calculate remaining transactions

    remaining = target - minimum_total

    # Distribute remaining transactions randomly

    additional_allocations = np.random.multinomial(
        remaining,
        np.ones(len(supplier_products)) / len(supplier_products)
    )

    # Store the allocation for each product

    for product_id, additional in zip(
        supplier_products,
        additional_allocations
    ):

        allocation_records.append({
            "supplier_id": supplier_id,
            "product_id": product_id,
            "transaction_count": MIN_TRANSACTIONS + additional
        })

# Convert allocation records into a DataFrame

transaction_allocation = pd.DataFrame(allocation_records)

# Validate purchase order transaction allocation

print("\nPURCHASE ORDER TRANSACTION ALLOCATION")

print(
    "Total allocated transactions:",
    transaction_allocation["transaction_count"].sum()
)

print("\nTransactions per supplier:")

print(
    transaction_allocation.groupby("supplier_id")[
        "transaction_count"
    ].sum()
)

print(
    "\nSupplier-product combinations below minimum:",
    (
        transaction_allocation["transaction_count"] < MIN_TRANSACTIONS
    ).sum()
)

print(
    "\nTotal supplier-product combinations:",
    len(transaction_allocation)
)

# Expand transaction allocation into individual purchase order lines

purchase_orders = transaction_allocation.loc[
    transaction_allocation.index.repeat(
        transaction_allocation["transaction_count"]
    )
].reset_index(drop=True)

# Remove the transaction count column

purchase_orders = purchase_orders.drop(
    columns=["transaction_count"]
)

# Display the generated transaction records

print("\nGENERATED PURCHASE ORDER LINES")

print(purchase_orders.head(10))

print("\nTotal purchase order lines:", len(purchase_orders))

# Validate expanded purchase order lines

print("\nEXPANDED PURCHASE ORDER VALIDATION")

print(
    "Total purchase order lines:",
    len(purchase_orders)
)

print("\nPurchase order lines per supplier:")

print(
    purchase_orders.groupby("supplier_id")["product_id"].count()
)

print(
    "\nUnique supplier-product combinations:",
    purchase_orders.groupby(
        ["supplier_id", "product_id"]
    ).ngroups
)


# Create purchase order groups

purchase_order_records = []

po_counter = 1

# Process each supplier separately

for supplier_id in purchase_orders["supplier_id"].unique():

    # Select records belonging to the current supplier

    supplier_lines = purchase_orders[
        purchase_orders["supplier_id"] == supplier_id
    ].copy()

    # Create a separate list of records for each product

    product_queues = {}

    for product_id, product_group in supplier_lines.groupby("product_id"):

        product_records = product_group.to_dict("records")

        # Randomly shuffle the records for each product

        shuffled_indices = np.random.permutation(len(product_records))

        product_queues[product_id] = [
            product_records[i] for i in shuffled_indices
        ]

    # Determine the number and sizes of purchase orders

    remaining_lines = len(supplier_lines)

    group_sizes = []

    while remaining_lines > 0:

        valid_sizes = [
            size for size in [2, 3, 4]
            if size <= remaining_lines
            and remaining_lines - size != 1
        ]

        group_size = np.random.choice(valid_sizes)

        group_sizes.append(group_size)

        remaining_lines -= group_size

    # Create empty purchase order groups

    purchase_order_groups = [
        [] for _ in group_sizes
    ]

    # Track the remaining capacity of each group

    group_capacities = group_sizes.copy()

    # Process products with the highest number of records first

    sorted_products = sorted(
        product_queues.items(),
        key=lambda item: len(item[1]),
        reverse=True
    )

    # Distribute product records across different purchase orders

    for product_id, product_records in sorted_products:

        for record in product_records:

            # Find groups that have space and do not contain this product

            available_groups = [
                i for i, group in enumerate(purchase_order_groups)
                if group_capacities[i] > 0
                and product_id not in [
                    line["product_id"] for line in group
                ]
            ]

            if not available_groups:
                raise ValueError(
                    f"Unable to allocate {product_id} "
                    f"for supplier {supplier_id}."
                )

            # Identify groups with the most available space

            max_capacity = max(
                group_capacities[i] for i in available_groups
            )

            best_groups = [
                i for i in available_groups
                if group_capacities[i] == max_capacity
            ]

            # Randomly select one of the best available groups

            selected_group = np.random.choice(best_groups)

            # Add the product record to the selected group

            purchase_order_groups[selected_group].append(record)

            group_capacities[selected_group] -= 1

    # Assign purchase order numbers after successful allocation

    for group in purchase_order_groups:

        po_number = f"PO-2025-{po_counter:04d}"

        for record in group:

            purchase_order_records.append({
                "po_number": po_number,
                "supplier_id": supplier_id,
                "product_id": record["product_id"]
            })

        po_counter += 1

# Convert the generated records into a DataFrame

purchase_orders = pd.DataFrame(purchase_order_records)

# Generate neutral purchase order identifiers

po_number_map = {
    old_number: f"PO-{i:06d}"
    for i, old_number in enumerate(
        purchase_orders["po_number"].drop_duplicates(),
        start=1
    )
}

purchase_orders["po_number"] = purchase_orders["po_number"].map(
    po_number_map
)

print("\nPURCHASE ORDER GROUPING COMPLETED")

print("Total purchase order lines:", len(purchase_orders))

print("Total unique purchase orders:", purchase_orders["po_number"].nunique())


# Validate purchase order grouping

print("\nPURCHASE ORDER GROUPING VALIDATION")

print("Total purchase order lines:", len(purchase_orders))

print("Unique purchase orders:", purchase_orders["po_number"].nunique())

print("\nPurchase order line distribution:")

print(
    purchase_orders.groupby("po_number")
    .size()
    .value_counts()
    .sort_index()
)

print(
    "\nPurchase orders with fewer than 2 lines:",
    (purchase_orders.groupby("po_number").size() < 2).sum()
)

print(
    "\nPurchase orders with more than 4 lines:",
    (purchase_orders.groupby("po_number").size() > 4).sum()
)

print(
    "\nPurchase orders containing multiple suppliers:",
    (
        purchase_orders.groupby("po_number")["supplier_id"].nunique() > 1
    ).sum()
)

print(
    "\nDuplicate products within the same purchase order:",
    purchase_orders.duplicated(
        subset=["po_number", "product_id"]
    ).sum()
)

# Validate purchase order identifiers

print("\nPURCHASE ORDER IDENTIFIER VALIDATION")

print("Sample purchase order identifiers:")
print(purchase_orders["po_number"].drop_duplicates().head(5).tolist())

print(
    "Missing purchase order identifiers:",
    purchase_orders["po_number"].isna().sum()
)


# Generate order dates for each unique purchase order

# Get all unique purchase order numbers

unique_po_numbers = purchase_orders["po_number"].drop_duplicates()

# Define the permitted order date range

date_range = pd.date_range(
    start="2025-01-01",
    end="2026-12-31",
    freq="D"
)

# Assign one random date to each purchase order

po_dates = pd.DataFrame({
    "po_number": unique_po_numbers,
    "order_date": np.random.choice(
        date_range,
        size=len(unique_po_numbers)
    )
})

# Attach the order dates to the purchase order lines

purchase_orders = purchase_orders.merge(
    po_dates,
    on="po_number",
    how="left"
)

print("\nPURCHASE ORDER DATES GENERATED")

print(purchase_orders.head(10))

print(
    "Unique purchase orders with assigned dates:",
    purchase_orders["po_number"].nunique()
)


# Validate purchase order dates

print("\nPURCHASE ORDER DATE VALIDATION")

print(
    "Total purchase order lines:",
    len(purchase_orders)
)

print(
    "Missing order dates:",
    purchase_orders["order_date"].isna().sum()
)

print(
    "Dates before January 2025:",
    (purchase_orders["order_date"] < "2025-01-01").sum()
)

print(
    "Dates after December 2026:",
    (purchase_orders["order_date"] > "2026-12-31").sum()
)

print(
    "Purchase orders with inconsistent order dates:",
    (
        purchase_orders.groupby("po_number")["order_date"]
        .nunique() > 1
    ).sum()
)

print("\nSample purchase order dates:")

print(
    purchase_orders[
        ["po_number", "supplier_id", "product_id", "order_date"]
    ].head(10)
)


# Attach supplier lead times to purchase order lines

purchase_orders = purchase_orders.merge(
    suppliers[["supplier_id", "promised_lead_time_days"]],
    on="supplier_id",
    how="left"
)

# Calculate promised delivery dates

purchase_orders["promised_date"] = (
    purchase_orders["order_date"]
    + pd.to_timedelta(
        purchase_orders["promised_lead_time_days"],
        unit="D"
    )
)

print("\nPROMISED DELIVERY DATES GENERATED")

print(
    purchase_orders[
        [
            "po_number",
            "supplier_id",
            "order_date",
            "promised_lead_time_days",
            "promised_date"
        ]
    ].head(10)
)


# Validate promised delivery dates

print("\nPROMISED DELIVERY DATE VALIDATION")

print(
    "Missing promised dates:",
    purchase_orders["promised_date"].isna().sum()
)

print(
    "Promised dates before order dates:",
    (
        purchase_orders["promised_date"]
        < purchase_orders["order_date"]
    ).sum()
)

print(
    "Purchase orders with inconsistent promised dates:",
    (
        purchase_orders.groupby("po_number")["promised_date"]
        .nunique() > 1
    ).sum()
)

print(
    "Incorrect promised lead time calculations:",
    (
        (
            purchase_orders["promised_date"]
            - purchase_orders["order_date"]
        ).dt.days
        != purchase_orders["promised_lead_time_days"]
    ).sum()
)

# Identify purchase order lines whose promised dates
# fall after the reporting cut-off

REPORTING_DATE = pd.Timestamp("2026-12-31")

future_due_lines = purchase_orders[
    purchase_orders["promised_date"] > REPORTING_DATE
]

print("\nFUTURE-DUE PURCHASE ORDER VALIDATION")

print(
    "Purchase order lines with future promised dates:",
    len(future_due_lines)
)

print(
    "Unique purchase orders with future promised dates:",
    future_due_lines["po_number"].nunique()
)

print("\nFuture-due lines by supplier:")

print(
    future_due_lines.groupby("supplier_id")
    .size()
)


# Define the reporting cut-off date

REPORTING_DATE = pd.Timestamp("2026-12-31")

# Define the target status allocation for each supplier

supplier_status_targets = {
    "SUP001": {"Delivered": 196, "Partially Delivered": 38, "Pending": 18, "Cancelled": 8},
    "SUP002": {"Delivered": 196, "Partially Delivered": 55, "Pending": 20, "Cancelled": 9},
    "SUP003": {"Delivered": 214, "Partially Delivered": 25, "Pending": 14, "Cancelled": 7},
    "SUP004": {"Delivered": 190, "Partially Delivered": 15, "Pending": 10, "Cancelled": 5},
    "SUP005": {"Delivered": 144, "Partially Delivered": 45, "Pending": 22, "Cancelled": 9},
    "SUP006": {"Delivered": 227, "Partially Delivered": 30, "Pending": 16, "Cancelled": 7},
    "SUP007": {"Delivered": 155, "Partially Delivered": 55, "Pending": 22, "Cancelled": 8},
    "SUP008": {"Delivered": 178, "Partially Delivered": 37, "Pending": 18, "Cancelled": 7}
}

# Create an empty order status column

purchase_orders["order_status"] = None

# Assign statuses separately for each supplier

for supplier_id, targets in supplier_status_targets.items():

    # Get all purchase order lines for the current supplier

    supplier_indices = purchase_orders.index[
        purchase_orders["supplier_id"] == supplier_id
    ]

    # Identify lines whose promised dates are after the reporting date

    future_due_indices = purchase_orders.index[
        (purchase_orders["supplier_id"] == supplier_id)
        & (purchase_orders["promised_date"] > REPORTING_DATE)
    ]

    # Assign all future-due lines as pending

    purchase_orders.loc[future_due_indices, "order_status"] = "Pending"

    # Calculate how many additional pending lines are required

    remaining_pending = (
        targets["Pending"] - len(future_due_indices)
    )

    # Identify lines whose promised dates have passed or fall on the cut-off date

    overdue_indices = purchase_orders.index[
        (purchase_orders["supplier_id"] == supplier_id)
        & (purchase_orders["promised_date"] <= REPORTING_DATE)
    ]

    # Randomly select additional overdue pending lines

    overdue_pending_indices = np.random.choice(
        overdue_indices,
        size=remaining_pending,
        replace=False
    )

    purchase_orders.loc[
        overdue_pending_indices, "order_status"
    ] = "Pending"

    # Identify all remaining lines without an assigned status

    remaining_indices = supplier_indices[
        ~supplier_indices.isin(
            list(future_due_indices) + list(overdue_pending_indices)
        )
    ]

    # Randomly shuffle the remaining purchase order lines

    shuffled_indices = np.random.permutation(
        remaining_indices.to_numpy()
    )

    # Assign cancelled and partially delivered statuses

    cancelled_count = targets["Cancelled"]
    partial_count = targets["Partially Delivered"]

    cancelled_indices = shuffled_indices[:cancelled_count]

    partial_indices = shuffled_indices[
        cancelled_count:cancelled_count + partial_count
    ]

    # Assign the remaining lines as delivered

    delivered_indices = shuffled_indices[
        cancelled_count + partial_count:
    ]

    purchase_orders.loc[
        cancelled_indices, "order_status"
    ] = "Cancelled"

    purchase_orders.loc[
        partial_indices, "order_status"
    ] = "Partially Delivered"

    purchase_orders.loc[
        delivered_indices, "order_status"
    ] = "Delivered"

print("\nPURCHASE ORDER STATUSES GENERATED")

print(purchase_orders[
    ["po_number", "supplier_id", "product_id", "promised_date", "order_status"]
].head(15))


print("\nPURCHASE ORDER STATUS VALIDATION")

# Overall status distribution

print("\nOverall status distribution:")
print(purchase_orders["order_status"].value_counts())

# Status distribution by supplier

print("\nStatus distribution by supplier:")
print(
    purchase_orders.groupby(
        ["supplier_id", "order_status"]
    ).size().unstack(fill_value=0)
)

# Check for missing statuses

print(
    "\nPurchase order lines without a status:",
    purchase_orders["order_status"].isna().sum()
)

# Count future-due pending lines

future_pending = purchase_orders[
    (purchase_orders["order_status"] == "Pending")
    & (purchase_orders["promised_date"] > REPORTING_DATE)
]

print(
    "\nFuture-due pending lines:",
    len(future_pending)
)

# Count overdue pending lines

overdue_pending = purchase_orders[
    (purchase_orders["order_status"] == "Pending")
    & (purchase_orders["promised_date"] <= REPORTING_DATE)
]

print(
    "Overdue pending lines:",
    len(overdue_pending)
)

# Check whether any future-due line has a non-pending status

incorrect_future_status = purchase_orders[
    (purchase_orders["promised_date"] > REPORTING_DATE)
    & (purchase_orders["order_status"] != "Pending")
]

print(
    "Future-due lines without Pending status:",
    len(incorrect_future_status)
)

print("\nPRODUCT QUANTITY UNIT REVIEW")

print(
    products[
        ["product_id", "product_name", "category", "unit"]
    ].to_string(index=False)
)

# Define quantity ranges for each product

quantity_ranges = {
    "PRD001": (50, 1000),
    "PRD002": (50, 1000),
    "PRD003": (20, 300),
    "PRD004": (10, 150),
    "PRD005": (5, 50),
    "PRD006": (10, 100),
    "PRD007": (20, 200),
    "PRD008": (10, 100),
    "PRD009": (10, 100),
    "PRD010": (20, 200),
    "PRD011": (20, 200),
    "PRD012": (10, 200),
    "PRD013": (10, 200),
    "PRD014": (5, 100),
    "PRD015": (5, 100),
    "PRD016": (10, 150),
    "PRD017": (10, 150),
    "PRD018": (10, 150),
    "PRD019": (25, 500),
    "PRD020": (25, 500),
    "PRD021": (25, 500),
    "PRD022": (20, 300),
    "PRD023": (20, 300),
    "PRD024": (50, 500),
    "PRD025": (5, 100),
    "PRD026": (5, 100),
    "PRD027": (5, 100),
    "PRD028": (5, 100),
    "PRD029": (20, 500),
    "PRD030": (5, 100)
}

# Check that every purchase order product has a defined quantity range

missing_quantity_ranges = set(
    purchase_orders["product_id"].unique()
) - set(quantity_ranges.keys())

if missing_quantity_ranges:
    raise ValueError(
        f"Missing quantity ranges for products: {missing_quantity_ranges}"
    )

# Generate ordered quantities for each purchase order line

purchase_orders["qty_ordered"] = 0

for product_id, (minimum, maximum) in quantity_ranges.items():

    # Identify purchase order lines for the current product

    product_indices = purchase_orders.index[
        purchase_orders["product_id"] == product_id
    ]

    # Generate random quantities within the approved range

    purchase_orders.loc[
        product_indices, "qty_ordered"
    ] = np.random.randint(
        minimum,
        maximum + 1,
        size=len(product_indices)
    )

# Convert ordered quantities to integers

purchase_orders["qty_ordered"] = purchase_orders[
    "qty_ordered"
].astype(int)

# Validate generated ordered quantities

print("\nORDERED QUANTITY VALIDATION")

print(
    "Missing ordered quantities:",
    purchase_orders["qty_ordered"].isna().sum()
)

print(
    "Zero or negative quantities:",
    (purchase_orders["qty_ordered"] <= 0).sum()
)

print(
    "Purchase order lines with quantities outside approved ranges:",
    sum(
        ~purchase_orders.loc[
            purchase_orders["product_id"] == product_id,
            "qty_ordered"
        ].between(minimum, maximum)
        for product_id, (minimum, maximum) in quantity_ranges.items()
    )
)

print("\nOrdered quantity summary:")
print(purchase_orders["qty_ordered"].describe())

# Count purchase order lines outside their approved quantity ranges

invalid_quantity_count = 0

for product_id, (minimum, maximum) in quantity_ranges.items():

    product_quantities = purchase_orders.loc[
        purchase_orders["product_id"] == product_id,
        "qty_ordered"
    ]

    invalid_quantity_count += (
        ~product_quantities.between(minimum, maximum)
    ).sum()

print(
    "Purchase order lines with quantities outside approved ranges:",
    invalid_quantity_count
)

# Generate quantities received based on order status

# Initialise received quantities to zero

purchase_orders["qty_received"] = 0

# Identify fully delivered purchase order lines

delivered_mask = (
    purchase_orders["order_status"] == "Delivered"
)

# Fully delivered lines receive the entire ordered quantity

purchase_orders.loc[
    delivered_mask, "qty_received"
] = purchase_orders.loc[
    delivered_mask, "qty_ordered"
]

# Identify partially delivered purchase order lines

partial_mask = (
    purchase_orders["order_status"] == "Partially Delivered"
)

# Generate random received quantities for partially delivered lines

purchase_orders.loc[
    partial_mask, "qty_received"
] = purchase_orders.loc[
    partial_mask, "qty_ordered"
].apply(
    lambda quantity: np.random.randint(1, quantity)
)

# Pending and cancelled lines remain at zero received quantity

# Validate received quantities

print("\nRECEIVED QUANTITY VALIDATION")

print(
    "Missing received quantities:",
    purchase_orders["qty_received"].isna().sum()
)

print(
    "Negative received quantities:",
    (purchase_orders["qty_received"] < 0).sum()
)

print(
    "Received quantities exceeding ordered quantities:",
    (
        purchase_orders["qty_received"]
        > purchase_orders["qty_ordered"]
    ).sum()
)

print(
    "Delivered lines with incorrect received quantities:",
    (
        purchase_orders.loc[
            purchase_orders["order_status"] == "Delivered",
            "qty_received"
        ]
        !=
        purchase_orders.loc[
            purchase_orders["order_status"] == "Delivered",
            "qty_ordered"
        ]
    ).sum()
)

print(
    "Partially delivered lines with invalid quantities:",
    (
        (
            purchase_orders.loc[
                purchase_orders["order_status"] == "Partially Delivered",
                "qty_received"
            ] <= 0
        )
        |
        (
            purchase_orders.loc[
                purchase_orders["order_status"] == "Partially Delivered",
                "qty_received"
            ]
            >=
            purchase_orders.loc[
                purchase_orders["order_status"] == "Partially Delivered",
                "qty_ordered"
            ]
        )
    ).sum()
)

print(
    "Pending or cancelled lines with received quantities:",
    (
        purchase_orders.loc[
            purchase_orders["order_status"].isin(
                ["Pending", "Cancelled"]
            ),
            "qty_received"
        ] != 0
    ).sum()
)

print("\nReceived quantity summary:")
print(purchase_orders["qty_received"].describe())

# Define supplier-specific rejection probability ranges

rejection_probability_ranges = {
    "SUP001": (0.01, 0.04),
    "SUP002": (0.04, 0.07),
    "SUP003": (0.01, 0.04),
    "SUP004": (0.01, 0.04),
    "SUP005": (0.08, 0.12),
    "SUP006": (0.01, 0.04),
    "SUP007": (0.04, 0.07),
    "SUP008": (0.01, 0.04)
}

# Generate rejected quantities

# Assign a random rejection probability to each supplier's order lines

purchase_orders["rejection_probability"] = 0.0

for supplier_id, (minimum, maximum) in rejection_probability_ranges.items():

    supplier_mask = (
        purchase_orders["supplier_id"] == supplier_id
    )

    purchase_orders.loc[
        supplier_mask, "rejection_probability"
    ] = np.random.uniform(
        minimum,
        maximum,
        size=supplier_mask.sum()
    )

# Generate rejected quantities using the binomial distribution

purchase_orders["qty_rejected"] = np.random.binomial(
    n=purchase_orders["qty_received"],
    p=purchase_orders["rejection_probability"]
)

# Convert rejected quantities to integers

purchase_orders["qty_rejected"] = purchase_orders[
    "qty_rejected"
].astype(int)

# Validate rejected quantities

print("\nREJECTED QUANTITY VALIDATION")

print(
    "Missing rejected quantities:",
    purchase_orders["qty_rejected"].isna().sum()
)

print(
    "Negative rejected quantities:",
    (purchase_orders["qty_rejected"] < 0).sum()
)

print(
    "Rejected quantities exceeding received quantities:",
    (
        purchase_orders["qty_rejected"]
        > purchase_orders["qty_received"]
    ).sum()
)

print(
    "Rejected quantities for lines with zero received quantity:",
    (
        purchase_orders.loc[
            purchase_orders["qty_received"] == 0,
            "qty_rejected"
        ] != 0
    ).sum()
)

print(
    "Rejected quantities outside supplier probability ranges:",
    (
        ~purchase_orders.apply(
            lambda row: (
                rejection_probability_ranges[row["supplier_id"]][0]
                <= row["rejection_probability"]
                <= rejection_probability_ranges[row["supplier_id"]][1]
            ),
            axis=1
        )
    ).sum()
)

print("\nRejected quantity summary:")
print(purchase_orders["qty_rejected"].describe())

# Summarise rejected quantities by supplier

supplier_rejection_summary = purchase_orders.groupby(
    "supplier_id"
).agg(
    total_received=("qty_received", "sum"),
    total_rejected=("qty_rejected", "sum")
)

supplier_rejection_summary["rejection_rate"] = (
    supplier_rejection_summary["total_rejected"]
    / supplier_rejection_summary["total_received"]
    * 100
)

print("\nSUPPLIER REJECTION SUMMARY")
print(supplier_rejection_summary.round(2))


# Define supplier-specific late delivery probabilities

late_delivery_probabilities = {
    "SUP001": 0.30,
    "SUP002": 0.60,
    "SUP003": 0.25,
    "SUP004": 0.10,
    "SUP005": 0.35,
    "SUP006": 0.25,
    "SUP007": 0.60,
    "SUP008": 0.30
}

# Create an empty delivery date column

purchase_orders["delivery_date"] = pd.Series(
    pd.NaT,
    index=purchase_orders.index,
    dtype="datetime64[ns]"
)

# Generate delivery dates separately for each supplier

for supplier_id, late_probability in late_delivery_probabilities.items():

    # Identify delivered and partially delivered purchase order lines

    eligible_indices = purchase_orders.index[
        (purchase_orders["supplier_id"] == supplier_id)
        & (
            purchase_orders["order_status"].isin(
                ["Delivered", "Partially Delivered"]
            )
        )
    ]

    # Randomly determine which eligible lines are delivered late

    late_flags = np.random.random(
        size=len(eligible_indices)
    ) < late_probability

    # Separate late deliveries from on-time deliveries

    late_indices = eligible_indices[late_flags]

    on_time_indices = eligible_indices[~late_flags]

    # Generate delivery dates for late deliveries

    late_days = np.random.randint(
        1,
        11,
        size=len(late_indices)
    )

    purchase_orders.loc[
        late_indices, "delivery_date"
    ] = (
        purchase_orders.loc[
            late_indices, "promised_date"
        ]
        + pd.to_timedelta(late_days, unit="D")
    )

    # Generate delivery dates for on-time deliveries

    early_days = np.random.randint(
        0,
        3,
        size=len(on_time_indices)
    )

    purchase_orders.loc[
        on_time_indices, "delivery_date"
    ] = (
        purchase_orders.loc[
            on_time_indices, "promised_date"
        ]
        - pd.to_timedelta(early_days, unit="D")
    )


# Validate delivery date generation

delivered_mask = purchase_orders["order_status"].isin(
    ["Delivered", "Partially Delivered"]
)

pending_cancelled_mask = purchase_orders["order_status"].isin(
    ["Pending", "Cancelled"]
)

# Check missing delivery dates for completed orders

missing_completed_dates = (
    purchase_orders.loc[
        delivered_mask, "delivery_date"
    ].isna().sum()
)

# Check delivery dates assigned to pending or cancelled orders

invalid_pending_dates = (
    purchase_orders.loc[
        pending_cancelled_mask, "delivery_date"
    ].notna().sum()
)

# Check delivery dates before order dates

delivery_before_order = (
    purchase_orders["delivery_date"]
    < purchase_orders["order_date"]
).sum()

# Check late deliveries

late_delivery_count = (
    purchase_orders.loc[
        delivered_mask, "delivery_date"
    ]
    > purchase_orders.loc[
        delivered_mask, "promised_date"
    ]
).sum()

# Check on-time deliveries

on_time_delivery_count = (
    purchase_orders.loc[
        delivered_mask, "delivery_date"
    ]
    <= purchase_orders.loc[
        delivered_mask, "promised_date"
    ]
).sum()

print("\nDELIVERY DATE VALIDATION")
print("------------------------")

print(
    "Completed orders with missing delivery dates:",
    missing_completed_dates
)

print(
    "Pending or cancelled orders with delivery dates:",
    invalid_pending_dates
)

print(
    "Delivery dates before order dates:",
    delivery_before_order
)

print(
    "Late deliveries:",
    late_delivery_count
)

print(
    "On-time deliveries:",
    on_time_delivery_count
)

# Display actual late delivery rates by supplier

supplier_delivery_performance = (
    purchase_orders.loc[delivered_mask]
    .assign(
        is_late=lambda df: (
            df["delivery_date"] > df["promised_date"]
        )
    )
    .groupby("supplier_id")
    .agg(
        total_completed_lines=("po_number", "count"),
        late_deliveries=("is_late", "sum")
    )
)

supplier_delivery_performance["late_delivery_rate"] = (
    supplier_delivery_performance["late_deliveries"]
    / supplier_delivery_performance["total_completed_lines"]
    * 100
).round(2)

print("\nSUPPLIER LATE DELIVERY PERFORMANCE")
print(supplier_delivery_performance)


# Define supplier-specific price factor ranges

supplier_price_factor_ranges = {
    "SUP001": (0.98, 1.05),
    "SUP002": (0.93, 0.99),
    "SUP003": (0.98, 1.05),
    "SUP004": (1.08, 1.15),
    "SUP005": (0.90, 0.98),
    "SUP006": (0.98, 1.05),
    "SUP007": (0.93, 0.99),
    "SUP008": (0.98, 1.05)
}

# Generate one price factor for each supplier

supplier_price_factors = {
    supplier_id: np.random.uniform(minimum, maximum)
    for supplier_id, (minimum, maximum)
    in supplier_price_factor_ranges.items()
}

# Attach the standard cost of each product to purchase order lines

purchase_orders = purchase_orders.merge(
    products[["product_id", "standard_cost"]],
    on="product_id",
    how="left"
)

# Assign the supplier price factor to each purchase order line

purchase_orders["supplier_price_factor"] = (
    purchase_orders["supplier_id"].map(
        supplier_price_factors
    )
)

# Apply the assumed annual price adjustment

purchase_orders["year_factor"] = (
    purchase_orders["order_date"].dt.year.map({
        2025: 1.00,
        2026: 1.05
    })
)

# Generate random transaction-level price variation

purchase_orders["price_variation"] = np.random.uniform(
    0.97,
    1.03,
    size=len(purchase_orders)
)

# Calculate the actual simulated unit purchase price

purchase_orders["unit_price"] = (
    purchase_orders["standard_cost"]
    * purchase_orders["supplier_price_factor"]
    * purchase_orders["year_factor"]
    * purchase_orders["price_variation"]
).round(2)


# Validate purchase price generation

missing_unit_prices = purchase_orders["unit_price"].isna().sum()

non_positive_prices = (
    purchase_orders["unit_price"] <= 0
).sum()

missing_standard_costs = (
    purchase_orders["standard_cost"].isna()
).sum()

missing_supplier_factors = (
    purchase_orders["supplier_price_factor"].isna()
).sum()

invalid_price_factors = 0

for supplier_id, (minimum, maximum) in supplier_price_factor_ranges.items():

    supplier_factors = purchase_orders.loc[
        purchase_orders["supplier_id"] == supplier_id,
        "supplier_price_factor"
    ]

    invalid_price_factors += (
        ~supplier_factors.between(minimum, maximum)
    ).sum()

print("\nPURCHASE PRICE VALIDATION")
print("-------------------------")

print("Missing unit prices:", missing_unit_prices)
print("Non-positive unit prices:", non_positive_prices)
print("Missing standard costs:", missing_standard_costs)
print("Missing supplier price factors:", missing_supplier_factors)
print("Price factors outside approved ranges:", invalid_price_factors)

print("\nUNIT PRICE SUMMARY")
print(purchase_orders["unit_price"].describe())


# Generate unique purchase order line identifiers

purchase_orders.insert(
    0,
    "po_line_id",
    [
        f"POL{i:06d}"
        for i in range(1, len(purchase_orders) + 1)
    ]
)

# Validate purchase order line identifiers

print("\nPURCHASE ORDER LINE ID VALIDATION")
print("---------------------------------")

print(
    "Total purchase order lines:",
    len(purchase_orders)
)

print(
    "Unique purchase order line IDs:",
    purchase_orders["po_line_id"].nunique()
)

print(
    "Duplicate purchase order line IDs:",
    purchase_orders["po_line_id"].duplicated().sum()
)

print(
    "Missing purchase order line IDs:",
    purchase_orders["po_line_id"].isna().sum()
)

print("\nSAMPLE PURCHASE ORDER LINE IDs")
print(purchase_orders["po_line_id"].head())


# Remove temporary simulation columns

temporary_columns = [
    "promised_lead_time_days",
    "standard_cost",
    "rejection_probability",
    "supplier_price_factor",
    "year_factor",
    "price_variation"
]

purchase_orders_final = purchase_orders.drop(
    columns=temporary_columns
)

# Arrange purchase order columns in the approved order

purchase_order_columns = [
    "po_line_id",
    "po_number",
    "supplier_id",
    "product_id",
    "order_date",
    "promised_date",
    "delivery_date",
    "qty_ordered",
    "qty_received",
    "qty_rejected",
    "unit_price",
    "order_status"
]

purchase_orders_final = purchase_orders_final[
    purchase_order_columns
]

# Display the final purchase order dataset structure

print("\nFINAL PURCHASE ORDER DATASET")
print("----------------------------")

print("Number of rows:", len(purchase_orders_final))

print("Number of columns:", len(purchase_orders_final.columns))

print("\nFinal columns:")
print(purchase_orders_final.columns.tolist())

print("\nSample records:")
print(purchase_orders_final.head())

print("\nDataset information:")
purchase_orders_final.info()


# Validate final dataset structure and relationships

print("\nFINAL DATASET VALIDATION")
print("------------------------")

print(
    "Duplicate purchase order line IDs:",
    purchase_orders_final["po_line_id"].duplicated().sum()
)

print(
    "Duplicate supplier IDs:",
    suppliers["supplier_id"].duplicated().sum()
)

print(
    "Duplicate product IDs:",
    products["product_id"].duplicated().sum()
)

print(
    "Invalid supplier references:",
    (~purchase_orders_final["supplier_id"].isin(
        suppliers["supplier_id"]
    )).sum()
)

print(
    "Invalid product references:",
    (~purchase_orders_final["product_id"].isin(
        products["product_id"]
    )).sum()
)

print(
    "Negative ordered quantities:",
    (purchase_orders_final["qty_ordered"] < 0).sum()
)

print(
    "Received quantities exceeding ordered quantities:",
    (
        purchase_orders_final["qty_received"]
        > purchase_orders_final["qty_ordered"]
    ).sum()
)

print(
    "Rejected quantities exceeding received quantities:",
    (
        purchase_orders_final["qty_rejected"]
        > purchase_orders_final["qty_received"]
    ).sum()
)

print(
    "Non-positive unit prices:",
    (purchase_orders_final["unit_price"] <= 0).sum()
)

print(
    "Accepted quantities below zero:",
    (
        purchase_orders_final["qty_received"]
        - purchase_orders_final["qty_rejected"]
        < 0
    ).sum()
)

print(
    "Delivery dates before order dates:",
    (
        purchase_orders_final["delivery_date"]
        < purchase_orders_final["order_date"]
    ).sum()
)

print(
    "Invalid delivery dates for pending or cancelled orders:",
    (
        purchase_orders_final["order_status"].isin(
            ["Pending", "Cancelled"]
        )
        & purchase_orders_final["delivery_date"].notna()
    ).sum()
)

print(
    "Missing delivery dates for completed orders:",
    (
        purchase_orders_final["order_status"].isin(
            ["Delivered", "Partially Delivered"]
        )
        & purchase_orders_final["delivery_date"].isna()
    ).sum()
)


# Export the final datasets to CSV

suppliers.to_csv(
    RAW_DATA_PATH / "suppliers.csv",
    index=False
)

products.to_csv(
    RAW_DATA_PATH / "products.csv",
    index=False
)

purchase_orders_final.to_csv(
    RAW_DATA_PATH / "purchase_orders.csv",
    index=False
)

print("\nDATASET EXPORT COMPLETED")
print("------------------------")

print("Suppliers exported:", len(suppliers))
print("Products exported:", len(products))
print("Purchase order lines exported:", len(purchase_orders_final))

print("\nFiles saved in:", RAW_DATA_PATH)