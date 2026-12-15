# Retail Sales Analytics

Dashboard and Python analysis of one year of retail sales: revenue by month and category, top products, average order value and channel mix.

> **Data note:** the dataset in `data/` is **synthetic/sample data** generated for
> portfolio purposes. It does not describe any real business or person.

## Dataset

`data/retail_sales.csv` — 1,524 synthetic orders in 2025 with date, category, product, quantity, unit price, discount, revenue and channel.

## Key insights (from `analysis/analyze.py`)

- Total revenue €34,309.86 from 1,524 orders (2,504 units), average order value €22.51.
- Clothing is the top category with €12,167.18 (35.5% of revenue).
- Best month was Dec at €4,148.69; December revenue is 100% above January.
- Top product by revenue: Sneakers (€4,764.86).
- Online sales make up 30.5% of revenue.

## How to run

Open `index.html` in a browser — the dashboard is plain HTML/CSS/JS with canvas
charts and no external dependencies, so it works offline.

Run the analysis (Python 3, standard library only):

```sh
python3 analysis/analyze.py
```

It reads the CSV in `data/`, prints the headline numbers, and writes
`analysis/insights.md`. The dashboard shows the same computed values.

## Structure

- `index.html`, `style.css`, `script.js` — dashboard
- `data/` — synthetic CSV dataset
- `analysis/analyze.py` — analysis script (standard library only)

Author: MD Ashraful Islam Anik
