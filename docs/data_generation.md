# Data Generation and Preparation

## 1. Introduction

This document explains how the simulated procurement datasets for the Supplier Performance and Procurement Cost Analysis project were created. The data was generated using Python because actual procurement records were not available for the project.

The purpose of generating the data was to create a structured dataset that could support the planned analysis of procurement expenditure, supplier pricing, delivery performance, order fulfilment and product quality.

Three datasets were created: suppliers, products and purchase orders. They were saved as separate CSV files to make it easier to manage and analyse the information.

## 2. Data Coverage and Structure

The simulated data covers purchase orders issued between January 2025 and December 2026. All financial values are represented in Nigerian Naira (NGN).

The datasets contain:

| Dataset | Number of records | Description |
|---|---:|---|
| Suppliers | 8 | Supplier identification, location and promised lead time. |
| Products | 30 | Product names, categories, specifications, units and reference costs. |
| Purchase orders | 2,000 | Individual product lines purchased from suppliers. |

The products represent materials and equipment commonly associated with engineering operations in the energy and oil and gas sector. They are grouped into five categories.

## 3. Tools and Approach

Python was used to generate the datasets. Pandas was used to organise the records into DataFrames, while NumPy supported random selection, quantity allocation and simulation.

A random seed of 42 was set to make the random generation reproducible when the script is run again without changes.

The generation process was organised in `src/generate_data.py`. The resulting CSV files were saved in the `data/raw/` directory.

## 4. Supplier and Product Design

Eight fictional suppliers were created, each with a unique supplier ID, name, location and promised delivery lead time.

Thirty products were also created and distributed across five categories:

| Product category | Number of products |
|---|---:|
| Electrical Materials | 6 |
| Safety Equipment and PPE | 5 |
| Steel and Iron Materials | 7 |
| Welding and Fabrication Consumables | 6 |
| Mechanical and Piping Components | 6 |
| **Total** | **30** |

Each product has a specification, unit of measurement and standard reference cost. The specifications and units are important because purchase prices should only be compared where products are sufficiently similar.

The standard cost is a simulated reference value. It is not an actual market quotation or a verified historical purchase price.

## 5. Supplier and Product Allocation

The suppliers were assigned different product categories based on the type of materials they were assumed to supply.

This was done to avoid a situation where every supplier supplied every product. It also allowed the analysis to compare suppliers that were eligible to supply the same products.

Each product was made available to at least four suppliers. This provided a reasonable basis for comparing purchase prices and performance across suppliers.

A minimum of ten purchase order lines was allocated to every eligible supplier-product combination. Additional transactions were distributed randomly among the eligible products for each supplier.

The allocation produced 2,000 purchase order lines.

The distribution of purchase order lines across suppliers was:

| Supplier ID | Number of purchase order lines |
|---|---:|
| SUP001 | 260 |
| SUP002 | 280 |
| SUP003 | 260 |
| SUP004 | 220 |
| SUP005 | 220 |
| SUP006 | 280 |
| SUP007 | 240 |
| SUP008 | 240 |
| **Total** | **2,000** |

The distribution is a simulation decision. It does not represent actual supplier demand or historical procurement activity.

## 6. Purchase Order Structure and Dates

Each purchase order line represents one product purchased from a supplier. A purchase order can contain between two and four different product lines.

The grouping process ensured that:

- All product lines belonging to the same purchase order have the same supplier.
- The same product does not appear more than once within a purchase order.
- Every purchase order line has a unique identifier.
- Each purchase order has one order date shared by all its product lines.

The order dates were randomly assigned within the period from 1 January 2025 to 31 December 2026.

The promised delivery date was calculated by adding each supplier's agreed lead time to the order date. The lead time was kept fixed for each supplier throughout the simulation.

This is a simplification because supplier lead times can change depending on the product, order size and prevailing operating conditions.

## 7. Order Status and Quantity Generation

Four order statuses were used: Delivered, Partially Delivered, Pending and Cancelled.

The final distribution was:

| Order status | Number of lines |
|---|---:|
| Delivered | 1,500 |
| Partially Delivered | 300 |
| Pending | 140 |
| Cancelled | 60 |
| **Total** | **2,000** |

A reporting cut-off date of 31 December 2026 was used when assigning order statuses. Orders with promised delivery dates after this date were retained as pending.

Ordered quantities were generated using product-specific minimum and maximum quantity ranges. This was done because the products have different units of measurement and would not reasonably share one quantity range.

Received quantities were generated according to the assigned order status:

- Delivered lines received the full quantity ordered.
- Partially delivered lines received more than zero but less than the quantity ordered.
- Pending and cancelled lines received zero quantities.

Rejected quantities were generated using supplier-specific rejection probability ranges. The ranges were designed to create different simulated quality profiles among suppliers.

The quantity rejected could not exceed the quantity received. Accepted quantity was defined as the quantity received less the quantity rejected.

The simulation assumes that rejected goods are not paid for. This assumption is used when calculating accepted procurement expenditure.

## 8. Delivery Date Generation

Delivery dates were generated for delivered and partially delivered purchase order lines. Pending and cancelled lines were assigned no delivery date.

Different late-delivery probabilities were assigned to the suppliers to create variations in their simulated delivery performance.

| Supplier ID | Assumed probability of late delivery |
|---|---:|
| SUP001 | 30% |
| SUP002 | 60% |
| SUP003 | 25% |
| SUP004 | 10% |
| SUP005 | 35% |
| SUP006 | 25% |
| SUP007 | 60% |
| SUP008 | 30% |

For lines classified as late, the delivery date was generated between one and ten days after the promised date.

For lines classified as on time, the delivery date was generated between the promised date and two days before it.

For partially delivered lines, the delivery date represents the final recorded receipt date rather than the date of the first delivery. Consequently, the delivery analysis measures the completion of the order line.

The generated dataset recorded 631 late deliveries and 1,169 on-time deliveries among the 1,800 completed lines. This represents an overall simulated late-delivery rate of approximately 35.06%.

These results reflect the assumptions and random generation process used in the project. They should not be interpreted as evidence of the actual performance of any supplier.

## 9. Purchase Price Generation

Purchase prices were generated using the standard cost of each product as a reference.

Different supplier price factor ranges were assigned to create variation in the prices offered by suppliers. A supplier received one randomly generated price factor within its assigned range, which was applied consistently across its transactions.

An additional annual adjustment was applied:

- 2025: 1.00
- 2026: 1.05

A random transaction-level price variation between 0.97 and 1.03 was also applied.

The unit price was calculated as:

Unit Price = Standard Cost * Supplier Price Factor * Year Factor * Price Variation

Prices were rounded to two decimal places.

The 5% annual adjustment is a simulation assumption. It is not based on verified market inflation or actual supplier price records.

Price comparisons will be made for the same products across suppliers, with consideration given to the purchase period.

## 10. Data Validation

Validation checks were performed during data generation to identify inconsistencies before the datasets were exported.

The checks covered:

- Unique supplier, product and purchase order line identifiers.
- Valid supplier and product references.
- Positive unit prices.
- Non-negative ordered, received and rejected quantities.
- Received quantities not exceeding ordered quantities.
- Rejected quantities not exceeding received quantities.
- Consistency between order status and quantities.
- Valid relationships between order, promised and delivery dates.
- Appropriate delivery date treatment for pending and cancelled orders.

The exported datasets were also read back into Pandas to confirm their structure and check for missing values and duplicate identifiers.

The final datasets contained eight supplier records, 30 product records and 2,000 purchase order lines. The 200 missing delivery dates in the purchase order dataset were expected because pending and cancelled lines do not have delivery dates.

## 11. Limitations and Assumptions

The datasets are simulated and were not obtained from an actual organisation. The supplier pricing, rejection and delivery profiles were introduced to create different performance conditions for analysis.

The supplier-product allocation, transaction distribution, quantity ranges and annual price adjustment are also assumptions made for the project.

The simulation uses one final delivery date per purchase order line. It does not capture multiple delivery batches or changes in supplier lead times over time.

These limitations should be considered when interpreting the analytical findings. The results will demonstrate how procurement data can be examined and how supplier performance measures can support business decisions. They should not be presented as actual market evidence or the historical performance of real suppliers.