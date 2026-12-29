# ============================================================
# ELECTROCAP INDUSTRIES
# Synthetic Data Generation Project
# ============================================================

import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------------------------

# Set a random seed so that results are reproducible
np.random.seed(42)

# Identify the main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define where raw datasets will be stored
RAW_DATA_DIR = PROJECT_DIR / "data" / "raw"

# Create the raw data folder if it doesn't exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 2. GENERATE PRODUCTS DATASET
# ------------------------------------------------------------

# Define the number of products
NUM_PRODUCTS = 100

# Define product categories and their families
product_families = {
    "Ceramic": [
        "Multilayer Ceramic Capacitor",
        "High Voltage Ceramic Capacitor",
        "Safety Ceramic Capacitor",
        "Automotive Ceramic Capacitor",
        "General Purpose Ceramic Capacitor"
    ],

    "Aluminum Electrolytic": [
        "Radial Aluminum Capacitor",
        "SMD Aluminum Capacitor",
        "Snap-In Aluminum Capacitor",
        "Screw Terminal Aluminum Capacitor",
        "Conductive Polymer Aluminum Capacitor"
    ],

    "Film": [
        "Polypropylene Film Capacitor",
        "Polyester Film Capacitor",
        "Metallized Film Capacitor",
        "Power Film Capacitor",
        "Safety Film Capacitor"
    ],

    "Tantalum": [
        "Tantalum Chip Capacitor",
        "Polymer Tantalum Capacitor",
        "Molded Tantalum Capacitor",
        "High Reliability Tantalum Capacitor",
        "Automotive Tantalum Capacitor"
    ]
}

# Define target gross margin ranges by category
margin_ranges = {
    "Ceramic": (0.25, 0.35),
    "Aluminum Electrolytic": (0.20, 0.30),
    "Film": (0.23, 0.33),
    "Tantalum": (0.30, 0.40)
}

# Distribute products equally across the four categories
categories = np.repeat(list(product_families.keys()), NUM_PRODUCTS // 4)

# Shuffle category order to avoid grouping products by category
np.random.shuffle(categories)

# Generate product records
products = []

for i, category in enumerate(categories, start=1):

    # Select a product family within the category
    family = np.random.choice(product_families[category])

    # Generate a target margin within the category's range
    min_margin, max_margin = margin_ranges[category]
    target_margin = np.random.uniform(min_margin, max_margin)

    product = {
        "Product_ID": f"CAP-{i:04d}",
        "Product_Name": f"{family} - Model {i:03d}",
        "Category": category,
        "Product_Family": family,
        "Target_Margin_Pct": round(target_margin, 4)
    }

    products.append(product)

# Convert the records into a pandas DataFrame
products_df = pd.DataFrame(products)

# Save the dataset as a CSV file
products_df.to_csv(
    RAW_DATA_DIR / "products.csv",
    index=False
)

# Display a preview and basic checks
print("\nPRODUCTS DATASET GENERATED SUCCESSFULLY")
print(products_df.head(10))

print("\nDataset dimensions:")
print(products_df.shape)

print("\nProducts by category:")
print(products_df["Category"].value_counts())

print("\nMissing values:")
print(products_df.isnull().sum())

print("\nSaved to:")
print(RAW_DATA_DIR / "products.csv")

# ============================================================
# 3. GENERATE CUSTOMERS DATASET
# ============================================================

NUM_CUSTOMERS = 150

# European countries in our fictional market
countries = [
    "Portugal",
    "Germany",
    "France",
    "Italy",
    "Spain",
    "Netherlands",
    "Belgium",
    "Poland",
    "Czech Republic",
    "Austria"
]

# Customer business segments
segments = [
    "Distributor",
    "Manufacturer",
    "OEM"
]

# Payment terms
credit_terms_options = [30, 45, 60, 90]

customers = []

for i in range(1, NUM_CUSTOMERS + 1):

    customer = {
        "Customer_ID": f"CUST-{i:04d}",
        "Customer_Name": f"Customer Company {i:03d}",
        "Country": np.random.choice(countries),
        "Segment": np.random.choice(
            segments,
            p=[0.40, 0.35, 0.25]
        ),
        "Credit_Terms": np.random.choice(
            credit_terms_options
        )
    }

    customers.append(customer)

# Convert to DataFrame
customers_df = pd.DataFrame(customers)

# Save CSV
customers_df.to_csv(
    RAW_DATA_DIR / "customers.csv",
    index=False
)

# Display validation results
print("\nCUSTOMERS DATASET GENERATED SUCCESSFULLY")

print(customers_df.head(10))

print("\nDataset dimensions:")
print(customers_df.shape)

print("\nCustomers by country:")
print(customers_df["Country"].value_counts())

print("\nCustomers by segment:")
print(customers_df["Segment"].value_counts())

print("\nMissing values:")
print(customers_df.isnull().sum())

print("\nSaved to:")
print(RAW_DATA_DIR / "customers.csv")

# ============================================================
# 4. GENERATE HISTORICAL PRODUCT PRICES DATASET
# ============================================================

# Define the dates when prices become effective
effective_dates = pd.to_datetime([
    "2024-01-01",
    "2024-07-01",
    "2025-01-01",
    "2025-07-01"
])

price_history = []

# Generate an initial price for every product
for _, product in products_df.iterrows():

    product_id = product["Product_ID"]
    category = product["Category"]

    # Define a starting price based on product category
    category_prices = {
        "Ceramic": (0.05, 5.00),
        "Aluminum Electrolytic": (0.10, 15.00),
        "Film": (0.20, 25.00),
        "Tantalum": (0.30, 30.00)
    }

    min_price, max_price = category_prices[category]

    current_price = np.random.uniform(
        min_price,
        max_price
    )

    # Generate four historical price records
    for effective_date in effective_dates:

        # Apply a random price change
        price_change = np.random.uniform(0.95, 1.08)

        current_price = current_price * price_change

        price_record = {
            "Product_ID": product_id,
            "Effective_Date": effective_date,
            "List_Price": round(current_price, 2)
        }

        price_history.append(price_record)

# Convert records into a DataFrame
price_history_df = pd.DataFrame(price_history)

# Save dataset
price_history_df.to_csv(
    RAW_DATA_DIR / "product_price_history.csv",
    index=False
)

# Display validation results
print("\nPRODUCT PRICE HISTORY GENERATED SUCCESSFULLY")

print(price_history_df.head(10))

print("\nDataset dimensions:")
print(price_history_df.shape)

print("\nRecords per product:")
print(price_history_df.groupby("Product_ID").size().value_counts())

print("\nMissing values:")
print(price_history_df.isnull().sum())

print("\nSaved to:")
print(RAW_DATA_DIR / "product_price_history.csv")

# ============================================================
# 5. GENERATE HISTORICAL PRODUCT COSTS DATASET
# ============================================================

cost_history = []

# Iterate through every product
for _, product in products_df.iterrows():

    product_id = product["Product_ID"]
    category = product["Category"]

    # Define initial material cost ranges by category
    material_cost_ranges = {
        "Ceramic": (0.02, 2.00),
        "Aluminum Electrolytic": (0.05, 6.00),
        "Film": (0.10, 10.00),
        "Tantalum": (0.15, 12.00)
    }

    min_cost, max_cost = material_cost_ranges[category]

    # Generate initial material cost
    material_cost = np.random.uniform(
        min_cost,
        max_cost
    )

    # Generate initial production cost
    production_cost = material_cost * np.random.uniform(
        0.10, 0.30
    )

    # Generate initial packaging cost
    packaging_cost = material_cost * np.random.uniform(
        0.02, 0.08
    )

    # Generate four historical cost records
    for cost_date in effective_dates:

        # Simulate changes in material costs
        material_cost *= np.random.uniform(0.95, 1.10)

        # Simulate changes in production costs
        production_cost *= np.random.uniform(0.98, 1.06)

        # Simulate changes in packaging costs
        packaging_cost *= np.random.uniform(0.98, 1.04)

        # Calculate total unit cost
        total_unit_cost = (
            material_cost
            + production_cost
            + packaging_cost
        )

        cost_record = {
            "Product_ID": product_id,
            "Cost_Date": cost_date,
            "Material_Cost": round(material_cost, 4),
            "Production_Cost": round(production_cost, 4),
            "Packaging_Cost": round(packaging_cost, 4),
            "Total_Unit_Cost": round(total_unit_cost, 4)
        }

        cost_history.append(cost_record)

# Convert records into DataFrame
cost_history_df = pd.DataFrame(cost_history)

# Save CSV file
cost_history_df.to_csv(
    RAW_DATA_DIR / "product_cost_history.csv",
    index=False
)

# Display validation results
print("\nPRODUCT COST HISTORY GENERATED SUCCESSFULLY")

print(cost_history_df.head(10))

print("\nDataset dimensions:")
print(cost_history_df.shape)

print("\nRecords per product:")
print(cost_history_df.groupby("Product_ID").size().value_counts())

print("\nMissing values:")
print(cost_history_df.isnull().sum())

print("\nSaved to:")
print(RAW_DATA_DIR / "product_cost_history.csv")

# ============================================================
# 6. GENERATE SALES DATASET
# ============================================================

NUM_SALES = 5000

sales = []

# Create a lookup dictionary for historical prices
price_lookup = product_price_history_df = price_history_df.copy()

# Generate sales transactions
for i in range(1, NUM_SALES + 1):

    # Randomly select a product and customer
    product = products_df.sample(1).iloc[0]
    customer = customers_df.sample(1).iloc[0]

    product_id = product["Product_ID"]
    customer_id = customer["Customer_ID"]

    # Generate a random transaction date
    sale_date = pd.Timestamp(
        np.random.choice(
            pd.date_range("2024-01-01", "2025-12-31")
        )
    )

    # Find the latest list price applicable on sale date
    applicable_prices = price_lookup[
        (price_lookup["Product_ID"] == product_id)
        & (price_lookup["Effective_Date"] <= sale_date)
    ]

    list_price = applicable_prices.sort_values(
        "Effective_Date"
    ).iloc[-1]["List_Price"]

    # Generate discount between 0% and 20%
    discount_pct = np.random.uniform(0, 0.20)

    # Calculate actual selling price
    unit_price = list_price * (1 - discount_pct)

    # Generate quantity sold
    quantity = np.random.randint(10, 2001)

    sale = {
        "Sale_ID": f"SALE-{i:05d}",
        "Sale_Date": sale_date,
        "Product_ID": product_id,
        "Customer_ID": customer_id,
        "Quantity": quantity,
        "List_Price": round(list_price, 2),
        "Unit_Price": round(unit_price, 2),
        "Discount_Pct": round(discount_pct, 4)                            
    }

    sales.append(sale)

# Convert to DataFrame
sales_df = pd.DataFrame(sales)

# Save CSV
sales_df.to_csv(
    RAW_DATA_DIR / "sales.csv",
    index=False
)

# Display validation results
print("\nSALES DATASET GENERATED SUCCESSFULLY")

print(sales_df.head(10))

print("\nDataset dimensions:")
print(sales_df.shape)

print("\nTotal revenue:")
print(
    round(
        (sales_df["Quantity"] * sales_df["Unit_Price"]).sum(),
        2
    )
)

print("\nAverage discount:")
print(
    round(sales_df["Discount_Pct"].mean() * 100, 2),
    "%"
)

print("\nMissing values:")
print(sales_df.isnull().sum())

print("\nSaved to:")
print(RAW_DATA_DIR / "sales.csv")


# ============================================================
# 7. GENERATE QUOTATIONS DATASET
# ============================================================

NUM_QUOTATIONS = 1000

quotations = []

# Possible quotation statuses
quotation_statuses = [
    "Accepted",
    "Rejected",
    "Pending",
    "Expired"
]

# Probabilities for each status
status_probabilities = [0.35, 0.25, 0.20, 0.20]

# Generate quotation records
for i in range(1, NUM_QUOTATIONS + 1):

    # Randomly select a customer
    customer = customers_df.sample(1).iloc[0]

    customer_id = customer["Customer_ID"]

    # Generate quotation date
    quote_date = pd.Timestamp(
        np.random.choice(
            pd.date_range("2024-01-01", "2025-11-30")
        )
    )

    # Randomly select quotation status
    status = np.random.choice(
        quotation_statuses,
        p=status_probabilities
    )

    # Generate quotation validity
    validity_days = int(
        np.random.choice([30, 45, 60])
    )

    # Calculate expiry date
    expiry_date = quote_date + pd.Timedelta(
        days=validity_days
    )

    # Accepted date only exists for accepted quotations
    if status == "Accepted":

        acceptance_days = np.random.randint(
            1, validity_days + 1
        )

        accepted_date = quote_date + pd.Timedelta(
            days=int(acceptance_days)
        )

    else:
        accepted_date = pd.NaT

    quotation = {
        "Quote_ID": f"QUOTE-{i:05d}",
        "Customer_ID": customer_id,
        "Quote_Date": quote_date,
        "Status": status,
        "Validity_Days": validity_days,
        "Expiry_Date": expiry_date,
        "Accepted_Date": accepted_date
    }

    quotations.append(quotation)


# Convert to DataFrame
quotations_df = pd.DataFrame(quotations)


# Save CSV file
quotations_df.to_csv(
    RAW_DATA_DIR / "quotations.csv",
    index=False
)


# ============================================================
# VALIDATION
# ============================================================

print("\nQUOTATIONS DATASET GENERATED SUCCESSFULLY")

print("\nFirst 10 records:")
print(quotations_df.head(10))

print("\nDataset dimensions:")
print(quotations_df.shape)

print("\nQuotation status distribution:")
print(quotations_df["Status"].value_counts())

print("\nMissing values:")
print(quotations_df.isnull().sum())

print("\nDuplicate quotation IDs:")
print(quotations_df["Quote_ID"].duplicated().sum())

print("\nSaved to:")
print(RAW_DATA_DIR / "quotations.csv")


# ============================================================
# 8. GENERATE QUOTATION LINES DATASET
# ============================================================

NUM_QUOTATION_LINES = 2000

quotation_lines = []

# Create a lookup table for product prices
price_lookup = price_history_df.copy()

# Generate quotation lines
for i in range(1, NUM_QUOTATION_LINES + 1):

    # Randomly select an existing quotation
    quotation = quotations_df.sample(1).iloc[0]

    quote_id = quotation["Quote_ID"]
    quote_date = quotation["Quote_Date"]

    # Randomly select a product
    product = products_df.sample(1).iloc[0]

    product_id = product["Product_ID"]

    # Find the applicable list price on the quotation date
    applicable_prices = price_lookup[
        (price_lookup["Product_ID"] == product_id)
        & (price_lookup["Effective_Date"] <= quote_date)
    ]

    list_price = applicable_prices.sort_values(
        "Effective_Date"
    ).iloc[-1]["List_Price"]

    # Generate requested quantity
    quantity = int(
        np.random.randint(10, 5001)
    )

    # Generate discount between 0% and 25%
    discount_pct = np.random.uniform(0, 0.25)

    # Calculate quoted price
    quoted_price = list_price * (1 - discount_pct)

    # Generate a competitor price around the list price
    competitor_price = list_price * np.random.uniform(
        0.85, 1.15
    )

    quotation_line = {
        "Quote_Line_ID": f"QL-{i:05d}",
        "Quote_ID": quote_id,
        "Product_ID": product_id,
        "Quantity": quantity,
        "List_Price": round(list_price, 2),
        "Quoted_Price": round(quoted_price, 2),
        "Discount_Pct": round(discount_pct, 4),
        "Competitor_Price": round(
            competitor_price, 2
        )
    }

    quotation_lines.append(quotation_line)


# Convert to DataFrame
quotation_lines_df = pd.DataFrame(quotation_lines)


# Save CSV file
quotation_lines_df.to_csv(
    RAW_DATA_DIR / "quotation_lines.csv",
    index=False
)


# ============================================================
# VALIDATION
# ============================================================

print("\nQUOTATION LINES DATASET GENERATED SUCCESSFULLY")

print("\nFirst 10 records:")
print(quotation_lines_df.head(10))

print("\nDataset dimensions:")
print(quotation_lines_df.shape)

print("\nNumber of unique quotations:")
print(quotation_lines_df["Quote_ID"].nunique())

print("\nNumber of unique products:")
print(quotation_lines_df["Product_ID"].nunique())

print("\nAverage discount:")
print(
    round(
        quotation_lines_df["Discount_Pct"].mean() * 100,
        2
    ),
    "%"
)

print("\nMissing values:")
print(quotation_lines_df.isnull().sum())

print("\nDuplicate quotation line IDs:")
print(
    quotation_lines_df["Quote_Line_ID"].duplicated().sum()
)

print("\nSaved to:")
print(RAW_DATA_DIR / "quotation_lines.csv")


# ============================================================
# 9. DATA QUALITY VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("DATA QUALITY VALIDATION")
print("=" * 60)

# ------------------------------------------------------------
# 1. Check dataset dimensions
# ------------------------------------------------------------

datasets = {
    "Products": products_df,
    "Customers": customers_df,
    "Price History": price_history_df,
    "Cost History": cost_history_df,
    "Sales": sales_df,
    "Quotations": quotations_df,
    "Quotation Lines": quotation_lines_df
}

print("\nDATASET DIMENSIONS")

for name, df in datasets.items():
    print(f"{name}: {df.shape}")


# ------------------------------------------------------------
# 2. Check missing values
# ------------------------------------------------------------

print("\nMISSING VALUES")

for name, df in datasets.items():
    missing = df.isnull().sum().sum()
    print(f"{name}: {missing}")


# ------------------------------------------------------------
# 3. Check duplicate primary keys
# ------------------------------------------------------------

print("\nDUPLICATE PRIMARY KEYS")

primary_keys = {
    "Products": ("Product_ID", products_df),
    "Customers": ("Customer_ID", customers_df),
    "Sales": ("Sale_ID", sales_df),
    "Quotations": ("Quote_ID", quotations_df),
    "Quotation Lines": ("Quote_Line_ID", quotation_lines_df)
}

for name, (column, df) in primary_keys.items():
    duplicates = df[column].duplicated().sum()
    print(f"{name}: {duplicates}")


# ------------------------------------------------------------
# 4. Check referential integrity
# ------------------------------------------------------------

print("\nREFERENTIAL INTEGRITY")

valid_product_ids = set(products_df["Product_ID"])
valid_customer_ids = set(customers_df["Customer_ID"])
valid_quote_ids = set(quotations_df["Quote_ID"])

print(
    "Sales with invalid Product_ID:",
    (~sales_df["Product_ID"].isin(valid_product_ids)).sum()
)

print(
    "Sales with invalid Customer_ID:",
    (~sales_df["Customer_ID"].isin(valid_customer_ids)).sum()
)

print(
    "Quotations with invalid Customer_ID:",
    (~quotations_df["Customer_ID"].isin(valid_customer_ids)).sum()
)

print(
    "Quotation lines with invalid Quote_ID:",
    (~quotation_lines_df["Quote_ID"].isin(valid_quote_ids)).sum()
)

print(
    "Quotation lines with invalid Product_ID:",
    (~quotation_lines_df["Product_ID"].isin(valid_product_ids)).sum()
)


# ------------------------------------------------------------
# 5. Check numerical business rules
# ------------------------------------------------------------

print("\nNUMERICAL VALIDATION")

print(
    "Sales with non-positive quantities:",
    (sales_df["Quantity"] <= 0).sum()
)

print(
    "Sales with non-positive unit prices:",
    (sales_df["Unit_Price"] <= 0).sum()
)

print(
    "Sales with discounts outside 0-20%:",
    (
        (sales_df["Discount_Pct"] < 0)
        | (sales_df["Discount_Pct"] > 0.20)
    ).sum()
)

print(
    "Quotation lines with non-positive quantities:",
    (quotation_lines_df["Quantity"] <= 0).sum()
)

print(
    "Quotation lines with discounts outside 0-25%:",
    (
        (quotation_lines_df["Discount_Pct"] < 0)
        | (quotation_lines_df["Discount_Pct"] > 0.25)
    ).sum()
)

print(
    "Product costs with non-positive total cost:",
    (cost_history_df["Total_Unit_Cost"] <= 0).sum()
)


# ------------------------------------------------------------
# 6. Check quotation dates
# ------------------------------------------------------------

print("\nQUOTATION DATE VALIDATION")

invalid_expiry_dates = (
    quotations_df["Expiry_Date"]
    < quotations_df["Quote_Date"]
).sum()

invalid_acceptance_dates = (
    quotations_df["Accepted_Date"].notna()
    & (
        (quotations_df["Accepted_Date"]
         < quotations_df["Quote_Date"])
        | (quotations_df["Accepted_Date"]
           > quotations_df["Expiry_Date"])
    )
).sum()

print("Invalid expiry dates:", invalid_expiry_dates)
print("Invalid acceptance dates:", invalid_acceptance_dates)


# ------------------------------------------------------------
# 7. Check quotation status and acceptance date consistency
# ------------------------------------------------------------

print("\nQUOTATION STATUS VALIDATION")

invalid_status_dates = (
    (
        (quotations_df["Status"] == "Accepted")
        & quotations_df["Accepted_Date"].isna()
    )
    |
    (
        (quotations_df["Status"] != "Accepted")
        & quotations_df["Accepted_Date"].notna()
    )
).sum()

print(
    "Status and acceptance date inconsistencies:",
    invalid_status_dates
)


print("\n" + "=" * 60)
print("DATA QUALITY VALIDATION COMPLETED")
print("=" * 60)


