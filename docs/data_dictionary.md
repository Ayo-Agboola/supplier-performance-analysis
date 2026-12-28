# Data Dictionary and Data Collection Plan

## 1. Introduction

This defines the structure, fields, relationships and business rules for the simulated procurement dataset used in the Supplier Performance and Procurement Cost Analysis project.

The datasets contain information about suppliers, products and purchase order lines. They support the analysis of procurement expenditure, supplier price differences, delivery performance, order fulfilment and product quality.

The data was generated programmatically using Python. It is simulated and does not represent the actual procurement records of any organisation.

## 2. Data Coverage and Structure

The dataset covers the period from January 2025 to December 2026, with all financial values represented in Nigerian Naira (NGN).

The data is organised into three CSV files:

| Dataset | Number of records | Description |
|---|---:|---|
| Suppliers | 8 | Supplier information and agreed delivery lead times. |
| Products | 30 | Product descriptions, categories and reference costs. |
| Purchase Orders | 2,000 | Individual product lines purchased from suppliers. |

Each purchase order record will represent one product line on a purchase order. A purchase order may contain more than one product line, but each line will have one supplier, one product and one final delivery outcome.

## 3. Suppliers Dataset

The suppliers dataset contains the identifying information and agreed delivery lead time for each supplier.

| Field | Data type | Description | Analytical relevance |
|---|---|---|---|
| supplier_id | String | Unique identification code assigned to each supplier. | Links suppliers to purchase order records. |
| supplier_name | String | Name assigned to the supplier in the simulated dataset. | Identifies suppliers during analysis. |
| city | String | City where the supplier operates. | Provides basic supplier location information. |
| promised_lead_time_days | Integer | Number of calendar days the supplier agrees to take from the order date to the promised delivery date. | Supports the assessment of delivery commitments. |
| is_active | Boolean | Indicates whether the supplier is currently active in the simulated supplier records. | Provides information about supplier status. |

### 4. Products Dataset

The products dataset contains 30 fictional products commonly used in engineering operations within the energy and oil and gas sector. The products are grouped into five procurement categories: Electrical Materials, Safety Equipment and PPE, Steel and Iron Materials, Welding and Fabrication Consumables, and Mechanical and Piping Components.

Each product has a unique identifier, technical specification, unit of measurement and standard reference cost.

| Field | Description |
|---|---|
| `product_id` | Unique identifier assigned to each product. |
| `product_name` | Name of the product. |
| `category` | Procurement category to which the product belongs. |
| `specification` | Technical description, grade, size or other relevant product characteristics. |
| `unit` | Unit of measurement used for procurement, such as piece, metre, kilogram, tonne or length. |
| `standard_cost` | Reference procurement cost per unit, expressed in Nigerian Naira (NGN). |

**Product Categories**

1. Electrical Materials
2. Safety Equipment and PPE
3. Steel and Iron Materials
4. Welding and Fabrication Consumables
5. Mechanical and Piping Components

**Data considerations**

- Product specifications will be defined to support meaningful comparisons of purchase prices across suppliers.
- Products must have consistent units of measurement to ensure valid price comparisons.
- The standard cost serves as a reference value and does not represent the actual purchase price paid to a supplier.
- All product records are simulated for this project and do not represent actual procurement records from any company.

## 5. Purchase Orders Dataset

The purchase order dataset will contain the transaction-level information required to evaluate procurement expenditure and supplier performance.

Each record will represent one product line on a purchase order.

| Field | Data type | Description | Analytical relevance |
|---|---|---|---|
| po_line_id | String | Unique identification code for each purchase order line. | Identifies individual transaction records and prevents duplication. |
| po_number | String | Purchase order reference shared by product lines belonging to the same purchase order. | Identifies and groups purchase orders. |
| supplier_id | String | Identification code of the supplier responsible for the order. | Links each purchase order line to the suppliers dataset. |
| product_id | String | Identification code of the product purchased. | Links each purchase order line to the products dataset. |
| order_date | Date | Date the purchase order was issued to the supplier. | Supports time-based procurement analysis. |
| promised_date | Date | Date the supplier is expected to deliver the order, based on the agreed lead time. | Provides the reference date for delivery performance measurement. |
| delivery_date | Date or Null | Final date on which the goods recorded against the purchase order line were received. | Enables comparison between promised and actual delivery dates. |
| qty_ordered | Integer | Total quantity of the product requested on the purchase order line. | Measures the quantity requested and supports procurement value calculations. |
| qty_received | Integer | Total quantity physically received against the purchase order line, including items subsequently rejected during inspection. | Measures the quantity supplied by the supplier. |
| qty_rejected | Integer | Quantity received but rejected during inspection because it did not meet the required quality standard. | Supports product rejection and supplier quality analysis. |
| unit_price | Decimal | Actual purchase price per unit agreed for the product on that purchase order line. | Supports expenditure and supplier price comparison. |
| order_status | String | Final recorded status of the purchase order line. | Distinguishes completed, partially completed, pending and cancelled orders. |

## 6. Relationships Between the Datasets

The three datasets will be connected using their identification fields.

- `supplier_id` connects the suppliers dataset to the purchase order dataset.
- `product_id` connects the products dataset to the purchase order dataset.
- `po_line_id` uniquely identifies each purchase order line.
- `po_number` identifies the purchase order to which one or more product lines belong.

The suppliers and products datasets will each have a one-to-many relationship with the purchase order dataset. One supplier can supply several purchase order lines, and one product can appear in several purchase order lines.

## 7. Business Rules and Data Assumptions

The following rules guided the creation and interpretation of the simulated data.

### 7.1 Delivery records

1. Each purchase order line will have one final delivery date. Multiple delivery batches will not be modelled.
2. The promised delivery date will be calculated using the order date and the supplier's agreed lead time.
3. A delivered or partially delivered order line must have a delivery date.
4. Pending and cancelled order lines must not have a delivery date.
5. A delivery made on the promised date will be classified as on time. A delivery made after the promised date will be classified as late.

### 7.2 Quantity and product quality

1. `qty_received` represents the total quantity physically received, including goods subsequently rejected.
2. Accepted quantity will be calculated as:

   `accepted_quantity = qty_received - qty_rejected`

3. Rejected goods will be assumed not to be paid for.
4. The quantity rejected must not exceed the quantity received.
5. The quantity received must not exceed the quantity ordered.
6. A partially fulfilled order line will have a quantity received greater than zero but lower than the quantity ordered.

### 7.3 Procurement expenditure

The following calculations will be used:

**Ordered procurement value**

`ordered_value = qty_ordered * unit_price`

This represents the value of the quantity originally ordered.

**Accepted procurement value**

`accepted_value = (qty_received - qty_rejected) * unit_price`

This represents the value of the quantity accepted after inspection. It will serve as the primary measure of procurement expenditure because rejected goods are assumed not to be paid for.

The ordered value will also be retained to examine the difference between the value requested and the value of goods accepted.

### 7.4 Purchase price comparison

1. Purchase prices will only be compared across suppliers for the same product.
2. The date of purchase will be considered because prices may change during the analysis period.
3. The product's standard cost will serve as a reference benchmark, not as a substitute for actual purchase prices.
4. Comparisons will consider whether suppliers have sufficient transaction records to support a meaningful conclusion.

### 7.5 Order status

The following order statuses will be used:

| Status | Definition |
|---|---|
| Delivered | The full quantity ordered was physically received. |
| Partially Delivered | Some quantity was received, but the full quantity ordered was not received. |
| Pending | No quantity has been received, and the order has not been cancelled. |
| Cancelled | The order was cancelled without any quantity being received. |

The status will be consistent with the quantities and delivery date recorded for each purchase order line.

## 8. Performance Measures

The following measures will be calculated during the analysis rather than stored as original fields in the CSV files.

### 8.1 On-time delivery rate

`On-time delivery rate = (Number of eligible delivered lines delivered on or before the promised date / Total eligible completed lines) * 100`

Only delivered and partially delivered lines with valid delivery dates will be included. Pending and cancelled lines will be excluded.

### 8.2 Fulfilment rate

The fulfilment rate will be calculated for each purchase order line:

`Line fulfilment rate = (qty_received / qty_ordered) * 100`

The supplier-level fulfilment rate will be calculated as the average line fulfilment rate across the supplier's eligible purchase order lines.

This approach avoids adding quantities measured in different units. It also allows the analysis to compare how consistently suppliers fulfil the quantities requested.

Each eligible purchase order line contributes equally to the supplier-level average, regardless of the quantity ordered. This means the measure reflects the average line-level fulfilment performance rather than the proportion of total quantities received.

### 8.3 Rejection rate

The rejection rate will be calculated for each purchase order line where goods have been received:

`Line rejection rate = (qty_rejected / qty_received) * 100`

The supplier-level rejection rate will be calculated as the average line rejection rate across eligible purchase order lines with received quantities greater than zero.

Lines with no goods received will be excluded from this calculation because a rejection rate cannot be calculated without a received quantity.

This approach avoids combining quantities of different products and units of measurement. The number of eligible lines will also be considered when interpreting supplier performance.

Each eligible purchase order line contributes equally to the supplier-level average, regardless of the quantity received. The measure therefore reflects the average line-level rejection rate rather than the proportion of all received quantities rejected.

### 8.4 Accepted procurement value

`Accepted procurement value = (Quantity received - Quantity rejected) * Unit price`

This measures the value of goods accepted after inspection, based on the assumption that rejected goods are not paid for.

### 8.5 Supplier price comparison

The unit prices of the same product will be compared across suppliers. The analysis will also consider purchase dates and the number of comparable transactions.

## 9. Data Quality and Validation Rules

The generated datasets were checked against the following conditions before export.

| Area | Validation rule |
|---|---|
| Unique identifiers | Supplier IDs, product IDs and purchase order line IDs must be unique within their respective datasets. |
| Relationships | Every supplier ID and product ID in the purchase order dataset must exist in the corresponding reference dataset. |
| Required fields | Identification fields, dates, quantities, unit prices and order statuses must contain valid values. |
| Dates | The order date must not be later than the promised date. |
| Delivery dates | A delivery date must not be earlier than the order date. |
| Quantity values | Ordered, received and rejected quantities must not be negative. |
| Quantity limits | Quantity received must not exceed quantity ordered, and quantity rejected must not exceed quantity received. |
| Accepted quantity | Accepted quantity must not be negative. |
| Unit price | Unit price must be greater than zero. |
| Order status | Only the agreed order status values may be used. |
| Delivery consistency | Delivered and partially delivered lines must have a delivery date. Pending and cancelled lines must not have a delivery date. |
| Quantity consistency | Delivered lines must have received the full quantity ordered. Partially delivered lines must have received more than zero but less than the quantity ordered. Pending and cancelled lines must have zero quantities received and rejected. |