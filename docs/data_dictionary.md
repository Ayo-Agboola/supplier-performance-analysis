# Data Dictionary and Collection Plan

## 1. Introduction

This defines the datasets required for the Supplier Performance and Procurement Cost Analysis project. It describes the purpose of each dataset, the expected data fields, their meanings and how the datasets relate to one another.

The project will use simulated procurement records covering January 2025 to December 2026.

## 2. Data Collection Method

The data will be generated programmatically using Python to represent realistic procurement transactions.

The simulated records will be designed to reflect different supplier pricing patterns, delivery performance, order fulfilment levels and product quality outcomes.

The generated dataset will be used for analytical and educational purposes. It will not represent the actual performance of any organisation.

## 3. Dataset Structure

The project will use three related datasets:

1. Suppliers
2. Products
3. Purchase Orders

### 3.1 Suppliers Dataset

Purpose: To provide information about the suppliers included in the procurement records.

| Field | Description |
|---|---|
| supplier_id | Unique identifier for each supplier |
| supplier_name | Name assigned to the supplier |
| city | Supplier's business location |
| payment_terms_days | Agreed payment period in days |
| promised_lead_time_days | Expected delivery period after an order |
| onboarded_date | Date the supplier joined the business |
| is_active | Indicates whether the supplier is currently active |

### 3.2 Products Dataset

Purpose: To provide information about the products purchased by the business.

| Field | Description |
|---|---|
| product_id | Unique identifier for each product |
| product_name | Name of the product |
| category | Product classification |
| unit | Unit of measurement |
| standard_cost | Reference cost per unit |
| selling_price | Reference selling price per unit |

### 3.3 Purchase Orders Dataset

Purpose: To provide the transaction records required to evaluate procurement expenditure and supplier performance.

Each row will represent one product line on a purchase order.

| Field | Description |
|---|---|
| po_line_id | Unique identifier for each purchase order line |
| po_number | Purchase order reference number |
| supplier_id | Identifier of the supplier |
| product_id | Identifier of the purchased product |
| order_date | Date the purchase order was issued |
| promised_date | Agreed delivery date |
| delivery_date | Actual delivery date |
| qty_ordered | Quantity requested |
| qty_received | Total quantity physically received |
| qty_rejected | Quantity rejected after inspection |
| unit_price | Purchase price per unit |
| order_status | Current purchase order status |

## 4. Dataset Relationships

The suppliers dataset will connect to purchase orders through supplier_id.

The products dataset will connect to purchase orders through product_id.

The purchase orders dataset will serve as the primary transaction table for the analysis.

## 5. Proposed Data Coverage

| Dataset | Proposed size |
|---|---:|
| Suppliers | 8 records |
| Products | 30 records |
| Purchase order lines | Approximately 2,000 records |

Coverage period: January 2025 to December 2026.

## 6. Data Quality Considerations

The generated records will be checked for:

- Duplicate identifiers.
- Missing or invalid values.
- Invalid supplier and product references.
- Incorrect date relationships.
- Negative quantities or prices.
- Quantities received exceeding quantities ordered.
- Rejected quantities exceeding quantities received.
- Inconsistent purchase order statuses.

## 7. Analytical Relevance

The datasets will support the following analysis:

- Procurement expenditure and spending trends.
- Supplier expenditure comparisons.
- Purchase price comparisons for similar products.
- On-time delivery performance.
- Order fulfilment rates.
- Product rejection rates.
- Supplier performance evaluation.