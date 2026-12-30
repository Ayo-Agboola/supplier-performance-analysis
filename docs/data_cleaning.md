# Data Quality Assessment, Cleaning and Preparation

## 1. Introduction

This stage involved assessing the quality of the simulated procurement datasets and preparing them for subsequent analysis. The objective was to examine the datasets for missing values, duplicate records, invalid references, inconsistent formats and other data quality issues that could affect the reliability of the analysis.

Three datasets were assessed: suppliers, products and purchase orders. The original datasets were retained in the `data/raw/` directory, while separate working copies were created for the assessment and preparation activities.

The assessment was carried out using Python and Pandas in a Jupyter Notebook within Visual Studio Code.

## 2. Dataset Overview

The project contains three simulated procurement datasets covering January 2025 to December 2026.

| Dataset | Records | Columns |
|---|---:|---:|
| Suppliers | 8 | 5 |
| Products | 30 | 6 |
| Purchase Orders | 2,000 | 12 |

Each dataset serves a different purpose within the project.

The suppliers dataset contains supplier identification details, locations, promised lead times and active status.

The products dataset contains product identification details, categories, specifications, measurement units and reference standard costs.

The purchase orders dataset contains transaction-level procurement information, including supplier and product references, order dates, delivery dates, quantities, unit prices and order statuses. Each record represents one product line on a purchase order.

## 3. Data Quality Assessment

### 3.1 Dataset Structure and Data Types

The datasets were initially examined to understand their dimensions, column names and data types.

The assessment confirmed that the datasets contained the expected number of records and fields. The numerical, categorical and Boolean columns were also stored using appropriate data types.

However, the three date columns in the purchase orders dataset were initially stored as text. These columns were converted to datetime using Pandas to support date-based calculations and comparisons.

The affected columns were:

- `order_date`
- `promised_date`
- `delivery_date`

The conversion was completed successfully without errors.

### 3.2 Missing Values

Missing values were examined across the three datasets.

The suppliers and products datasets contained no missing values. The purchase orders dataset contained 200 missing values in the `delivery_date` column.

Further examination showed that these missing values belonged to pending and cancelled purchase order lines.

| Order Status | Records | Missing Delivery Dates |
|---|---:|---:|
| Pending | 140 | 140 |
| Cancelled | 60 | 60 |
| Delivered | 1,500 | 0 |
| Partially Delivered | 300 | 0 |
| **Total** | **2,000** | **200** |

The missing delivery dates were considered valid because pending orders had not received any goods, while cancelled orders were cancelled before delivery.

Consequently, these values were retained rather than filled with estimated dates or removed from the dataset.

### 3.3 Duplicate Records

Duplicate records were checked across the datasets. In addition, the primary identifiers were examined to ensure that supplier IDs, product IDs and purchase order line IDs were unique.

The assessment identified no duplicate records or repeated primary identifiers.

| Dataset | Duplicate Records |
|---|---:|
| Suppliers | 0 |
| Products | 0 |
| Purchase Orders | 0 |

No records were removed during this assessment.

### 3.4 Reference Integrity

The purchase orders dataset contains supplier and product identifiers that link transactions to the corresponding supplier and product records.

These references were examined to establish whether every supplier ID and product ID in the purchase orders dataset existed in the respective reference datasets.

No invalid supplier or product references were identified.

This confirmed that the purchase order records could be linked to the suppliers and products datasets without unmatched identifiers.

### 3.5 Quantity Validation

The quantity fields were examined to identify negative values, quantities received above the quantities ordered and rejected quantities exceeding received quantities.

The following checks were performed:

- Ordered quantities must not be negative.
- Received quantities must not be negative.
- Received quantities must not exceed ordered quantities.
- Rejected quantities must not be negative.
- Rejected quantities must not exceed received quantities.

No violations were identified.

The relationship between order status and quantities was also examined. Delivered orders had their full quantities received, partially delivered orders had received quantities below the quantities ordered, while pending and cancelled orders had no received quantities.

The results were consistent with the defined order status rules.

### 3.6 Date Validation

The purchase order dates were examined to ensure that the date relationships were logically consistent.

The checks covered the following conditions:

- Promised dates must not occur before order dates.
- Delivery dates must not occur before order dates.
- Pending and cancelled orders must not have delivery dates.
- Delivered and partially delivered orders must have recorded delivery dates.

No invalid date relationships were identified.

Delivery variance was also examined by calculating the difference between the actual delivery date and the promised date for completed purchase order lines.

The results were:

| Measure | Result |
|---|---:|
| Completed purchase order lines | 1,800 |
| Mean delivery variance | 1.23 days |
| Median delivery variance | 0 days |
| Minimum variance | -2 days |
| Maximum variance | 10 days |

A negative variance represents delivery before the promised date, while a positive variance represents delivery after the promised date.

For partially delivered orders, the recorded delivery date represents the final recorded receipt date. Therefore, the delivery variance measures completion against the promised date rather than the date of the first delivery.

### 3.7 Unit Price Validation

The `unit_price` column was examined to identify missing, zero or negative purchase prices.

No missing, zero or negative unit prices were identified.

The prices were retained as numerical values using the `float64` data type.

### 3.8 Text and Categorical Consistency

Text columns were examined for leading and trailing spaces. No additional spaces were identified in the text fields.

Categorical values were also inspected to identify unexpected entries and inconsistent labels.

The assessment confirmed four order statuses: Delivered, Partially Delivered, Pending and Cancelled.

The products dataset contained five product categories and eight distinct measurement units.

No inconsistent category labels or unexpected order status values were identified.

The supplier dataset showed that all eight simulated suppliers were marked as active. This was retained as provided in the simulated data.

### 3.9 Column Naming Convention

The column names were examined to confirm that they followed a consistent lowercase `snake_case` naming convention.

All original column names met this requirement. No column renaming was necessary.

Two temporary analytical columns, `order_year` and `order_month`, had been added to the purchase orders working dataset during the inspection process. These were removed before export because they were not part of the original dataset structure and could be recreated when required for time-based analysis.

## 4. Cleaning and Preparation Activities

The assessment did not identify invalid records requiring deletion or correction. Therefore, the preparation activities focused on the transformations necessary to make the datasets suitable for analysis.

The following activities were completed:

1. Created separate working copies of the original datasets to preserve the raw files.
2. Converted the purchase order date columns from text to datetime.
3. Retained the 200 missing delivery dates because they were valid for pending and cancelled orders.
4. Confirmed that text fields did not require whitespace standardisation.
5. Confirmed that categorical values and column names were consistent.
6. Removed the temporary `order_year` and `order_month` analytical columns from the purchase orders working dataset.
7. Exported the prepared datasets into the `data/processed/` directory.

No original records were deleted, and no missing delivery dates were artificially filled.

## 5. Prepared Datasets

Following the assessment and preparation activities, the three datasets were exported successfully.

| Prepared Dataset | Records | Columns | File Location |
|---|---:|---:|---|
| Suppliers | 8 | 5 | `data/processed/suppliers_clean.csv` |
| Products | 30 | 6 | `data/processed/products_clean.csv` |
| Purchase Orders | 2,000 | 12 | `data/processed/purchase_orders_clean.csv` |

The exported files were subsequently reloaded to verify that they retained the expected dimensions.

The verification returned the expected record and column counts for all three datasets. The 200 missing delivery dates were also preserved.

The date columns were exported in CSV format. They should therefore be converted to datetime again when the processed purchase orders dataset is loaded for subsequent analysis.

## 6. Limitations and Observations

Although the datasets passed the checks performed, some characteristics of the simulated data should be considered when interpreting subsequent findings.

First, all eight suppliers are marked as active. The dataset therefore does not provide an opportunity to examine differences between active and inactive suppliers.

Second, the 200 missing delivery dates are expected and relate to pending and cancelled purchase order lines. They should not be treated as missing information requiring imputation.

Third, the products dataset contains different measurement units, including metres, pieces, pairs, kilograms and sheets. Consequently, supplier quantities should not be aggregated across different products and interpreted as directly comparable volumes.

Fourth, the supplier profiles, transaction records, prices, delivery patterns and other procurement characteristics are simulated. The findings from subsequent analysis will demonstrate the analytical approach and should not be interpreted as evidence of actual supplier performance or prevailing market prices.

Finally, the annual average purchase price comparison showed that all 30 products recorded increases between 2025 and 2026. The average increase was 4.95%, with individual product increases ranging from 1.83% to 8.40%. These movements reflect the assumptions used in generating the simulated data and should not be interpreted as actual market inflation.

## 7. Conclusion

The data quality assessment and preparation activities confirmed that the three procurement datasets were structurally consistent and suitable for the next stage of the project.

No duplicate records, invalid supplier or product references, quantity violations, invalid date relationships or invalid unit prices were identified.

The only missing values were the 200 delivery dates associated with pending and cancelled purchase order lines. These were retained because their absence was consistent with the defined procurement process.

The necessary date conversion was completed, and the prepared datasets were successfully exported and verified.

The project can therefore proceed to the analytical stage using the prepared datasets stored in the `data/processed/` directory.