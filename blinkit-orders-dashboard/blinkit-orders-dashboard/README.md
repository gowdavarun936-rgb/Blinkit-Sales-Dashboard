# Blinkit Orders Dashboard

An interactive **Excel dashboard** analysing 5,000 Blinkit quick-commerce orders (16 Mar 2023 - 4 Nov 2024): monthly revenue, order volume, delivery performance and payment mix.

![Dashboard](images/dashboard.png)

> The workbook is saved with the slicers **payment_method = UPI + Wallet** and **Year = 2023 + 2024**, so the dashboard shows 2,458 orders worth 5,373,287. Use the slicers in Excel to switch to Card, Cash or a single year.

## Dashboard charts

| Chart | What it shows |
|---|---|
| **Monthly Order Sales vs Orders Count** | Sales (columns) and number of orders (line) per month |
| **Delivery Status vs Value** | Order value split by On Time / Slightly Delayed / Significantly Delayed |
| **Monthly Revenue** | Revenue trend by month |
| **Payment Method Contribution %** | Share of revenue by payment method |

| | |
|---|---|
| ![](images/chart_1_monthly_sales_vs_orders.png) | ![](images/chart_2_delivery_status_vs_value.png) |
| ![](images/chart_3_monthly_revenue.png) | ![](images/chart_4_payment_method_contribution.png) |

## Key metrics (all 5,000 orders, no slicer)

| Metric | Value |
|---|---|
| Total order value | 11,009,308 |
| Average order value | 2,201.9 |
| Orders | 5,000 |
| Unique customers | 2,172 |

## Key insights

- **7 in 10 orders arrive on time**: 69.4% on time, 20.7% slightly delayed (about 10 minutes late on average) and 9.9% significantly delayed (about 23 minutes late on average).
- **Payments are evenly split**: Card 26.0%, Cash 25.2%, Wallet 24.7% and UPI 24.1% of revenue, so no single method dominates.
- **Revenue is highest from April to October** and lower in January, February, November and December. Treat this with care: the data runs from mid-March 2023 to early November 2024, so January and February are covered only by 2024, December only by 2023, and the months are not equally represented.

## Workbook structure

| Sheet | Purpose |
|---|---|
| `DASHBOARD` | 4 charts, 2 slicers and the Blinkit logo |
| `line chart`, `BAR  CHART`, `COMBITIONAL CHART`, `PIE` | PivotTables feeding each chart |
| `blinkit_orders` | Raw data: order, customer, promised and actual delivery time, status, order value, payment method |

Excel features used: PivotTables, PivotCharts, Slicers (payment_method, Year), calculated `Year` (`YEAR()`) and `month name` (`TEXT()`) columns.

## Data notes

- The `blinkit_orders` sheet ends with a **"Total" row**, which is not an order and is excluded from the numbers above.
- `store_id` and `delivery_partner_id` are different for every order, so store-level or partner-level analysis is not possible with this data.

## Repository structure

```
.
├── data/blinkit_orders_dashboard.xlsx     # Excel dashboard + data
├── images/                                # Dashboard and chart images
├── assets/blinkit_logo.jpg                # Logo used in the dashboard
├── src/generate_dashboard_images.py       # Redraws the images with pandas + matplotlib
├── requirements.txt
├── LICENSE
└── README.md
```

## How to use

1. Open `data/blinkit_orders_dashboard.xlsx` in Microsoft Excel (slicers need Excel 2013+) and go to the **DASHBOARD** sheet.
2. To regenerate the images:

```bash
pip install -r requirements.txt
python src/generate_dashboard_images.py
```

## Disclaimer

This is a personal learning project. Blinkit and its logo belong to their respective owners, and the project is not affiliated with them.

## License

MIT (code and analysis only), see [LICENSE](LICENSE).
