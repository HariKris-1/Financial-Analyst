import sys
import os
import pandas as pd
from analysis import load_data, calculate_monthly_profit, calculate_financial_metrics, calculate_revenue_growth
from visualization import plot_revenue_expenses, plot_profit_trend, plot_profit_expenses_distribution
from insights import generate_insights

# Ensure plots display nicely
import matplotlib.pyplot as plt

def main():
    print("====================================================")
    print("OPERATIONAL TRANSACTION MONITORING SYSTEM")
    print("====================================================\n")
    
    # 1. Load Data
    data_path = os.path.join("data", "financial_data.csv")
    print(f"Loading data from {data_path}...")
    df = load_data(data_path)
    
    if df.empty:
        print("Failed to load data or data is empty. Exiting.")
        return

    # 2. Run Analysis
    print("Executing financial analysis modules...")
    df = calculate_monthly_profit(df)
    metrics = calculate_financial_metrics(df)
    df['Revenue Growth (%)'] = calculate_revenue_growth(df)
    
    # Fill NaN for first month growth for cleaner display
    df['Revenue Growth (%)'] = df['Revenue Growth (%)'].fillna(0)

    # 3. Print Professional Summary
    print("\n----------------------------------------------------")
    print("FINANCIAL SUMMARY REPORT")
    print("----------------------------------------------------")
    print(df.to_string(index=False, formatters={
        'Revenue': '${:,.2f}'.format,
        'Expenses': '${:,.2f}'.format,
        'Profit': '${:,.2f}'.format,
        'Revenue Growth (%)': '{:.2f}%'.format
    }))
    
    print("\n----------------------------------------------------")
    print("KEY METRICS")
    print("----------------------------------------------------")
    print(f"Total Revenue:   ${metrics['total_revenue']:,.2f}")
    print(f"Total Expenses:  ${metrics['total_expenses']:,.2f}")
    print(f"Total Profit:    ${metrics['total_profit']:,.2f}")
    print(f"Profit Margin:   {metrics['profit_margin']:.2f}%")
    
    # 4. Generate Insights
    print("\n----------------------------------------------------")
    print("BUSINESS INSIGHTS")
    print("----------------------------------------------------")
    insights_list, recommendation = generate_insights(df, metrics)
    for insight in insights_list:
        print(f"- {insight}")
    
    print(f"\n{recommendation}")
    
    # 5. Generate Graphs
    print("\n----------------------------------------------------")
    print("Generating visualizations...")
    print("Close the graph windows to proceed/finish.")
    
    # We will show them sequentially as per standard blocking maplotlib behavior
    # or we can inform the user.
    
    print("Displaying: Revenue vs Expenses...")
    plot_revenue_expenses(df)
    
    print("Displaying: Profit Trend...")
    plot_profit_trend(df)
    
    print("Displaying: Profit vs Expenses Distribution...")
    plot_profit_expenses_distribution(metrics['total_profit'], metrics['total_expenses'])
    
    print("\nAnalysis Complete. Exiting.")

if __name__ == "__main__":
    main()
