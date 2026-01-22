import matplotlib.pyplot as plt

def plot_revenue_expenses(df):
    """
    Generates a line chart for Revenue vs Expenses by month.
    
    Args:
        df (pd.DataFrame): DataFrame containing 'Month', 'Revenue', and 'Expenses'.
    """
    if df.empty:
        print("No data to visualize.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(df['Month'], df['Revenue'], marker='o', label='Revenue', color='green')
    plt.plot(df['Month'], df['Expenses'], marker='o', label='Expenses', color='red')
    
    plt.title('Monthly Revenue vs Expenses')
    plt.xlabel('Month')
    plt.ylabel('Amount ($)')
    plt.legend()
    plt.grid(True)
    plt.savefig('exports/revenue_vs_expenses.png')
    plt.close()

def plot_profit_trend(df):
    """
    Generates a line chart for Profit trend by month.
    
    Args:
        df (pd.DataFrame): DataFrame containing 'Month' and 'Profit'.
    """
    if df.empty or 'Profit' not in df.columns:
        print("No profit data to visualize.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(df['Month'], df['Profit'], marker='s', label='Profit', color='blue')
    
    plt.title('Monthly Profit Trend')
    plt.xlabel('Month')
    plt.ylabel('Profit ($)')
    plt.legend()
    plt.grid(True)
    plt.savefig('exports/profit_trend.png')
    plt.close()

def plot_profit_expenses_distribution(total_profit, total_expenses):
    """
    Generates a pie chart for Profit vs Expenses distribution.
    
    Args:
        total_profit (float): Total profit amount.
        total_expenses (float): Total expenses amount.
    """
    labels = ['Profit', 'Expenses']
    sizes = [total_profit, total_expenses]
    colors = ['lightgreen', 'lightcoral']
    explode = (0.1, 0)  # explode the Profit slice

    plt.figure(figsize=(8, 8))
    plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
            shadow=True, startangle=140)
    
    plt.title('Overall Profit vs Expenses Distribution')
    plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
    plt.savefig('exports/profit_vs_expenses_distribution.png')
    plt.close()
