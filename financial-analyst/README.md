# Operational Transaction Monitoring System

## Project Overview
The **Operational Transaction Monitoring System** is a robust Python-based tool designed for financial analysts. It automates the process of ingesting monthly financial records, performing key profitability analyses, and generating actionable business insights through both statistical summaries and data visualizations.

## Features
- **Automated Data Processing**: Seamlessly loads and processes CSV-based financial data.
- **Financial Metric Calculation**: Computes monthly profit, total revenue, total expenses, net profit, and profit margins.
- **Growth Tracking**: Analyzes month-over-month revenue growth trends.
- **Business Intelligence**: automatically generates human-readable insights regarding margin health and expense trends.
- **Visual Analytics**: Produces interactive charts using `matplotlib`:
  - Revenue vs Expenses comparison
  - Monthly Profit Trend
  - Profit vs Expenses Distribution (Pie Chart)

## Tech Stack
- **Languages**: Python 3.10+
- **Libraries**:
  - `pandas`: For high-performance data manipulation.
  - `numpy`: For numerical computations.
  - `matplotlib`: For generating professional plots and charts.

## Installation

Ensure you have Python 3.10 or higher installed.

1. Clone or download this project repository.
2. Navigate to the project directory:
   ```bash
   cd financial-analyst
   ```
3. Install the required dependencies:
   ```bash
   pip install pandas numpy matplotlib
   ```

## How to Run

Execute the main program script from the command line:

```bash
python main.py
```

## Sample Output Description

Upon running the application, you will see:
1.  **Console Output**: A structured table of monthly data, followed by summary metrics (Total Revenue, Profit Margin, etc.) and a section of bulleted business insights with a final strategic recommendation.
2.  **Visualizations**: Three separate graph windows will appear sequentially:
    - A line graph comparing Revenue and Expenses over time.
    - A line graph showing the Profit trend.
    - A pie chart illustrating the ratio of Profit to Expenses.

---
*Operational Transaction Monitoring System - Built for Financial Excellence*
