import pandas as pd

def load_data(filepath):
    """
    Loads the financial data from a CSV file.
    
    Args:
        filepath (str): Path to the CSV file.
        
    Returns:
        pd.DataFrame: DataFrame containing the financial data.
    """
    try:
        df = pd.read_csv(filepath)
        return df
    except FileNotFoundError:
        print(f"Error: The file at {filepath} was not found.")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred while loading data: {e}")
        return pd.DataFrame()

def calculate_monthly_profit(df):
    """
    Calculates the monthly profit (Revenue - Expenses).
    
    Args:
        df (pd.DataFrame): DataFrame with 'Revenue' and 'Expenses' columns.
        
    Returns:
        pd.DataFrame: DataFrame with an added 'Profit' column.
    """
    if df.empty:
        return df
    df['Profit'] = df['Revenue'] - df['Expenses']
    return df

def calculate_financial_metrics(df):
    """
    Calculates total revenue, total expenses, total profit, and profit margin.
    
    Args:
        df (pd.DataFrame): DataFrame with financial data including 'Profit'.
        
    Returns:
        dict: A dictionary containing the calculated metrics.
    """
    if df.empty:
        return {}
        
    total_revenue = df['Revenue'].sum()
    total_expenses = df['Expenses'].sum()
    total_profit = df['Profit'].sum()
    
    # Profit Margin = (Total Profit / Total Revenue) * 100
    profit_margin = (total_profit / total_revenue) * 100 if total_revenue != 0 else 0
    
    return {
        'total_revenue': total_revenue,
        'total_expenses': total_expenses,
        'total_profit': total_profit,
        'profit_margin': profit_margin
    }

def calculate_revenue_growth(df):
    """
    Calculates the month-over-month revenue growth percentage.
    
    Args:
        df (pd.DataFrame): DataFrame with 'Revenue' column.
        
    Returns:
        pd.Series: Series containing the month-over-month growth percentage.
    """
    if df.empty:
        return pd.Series()
    
    # pct_change() calculates percentage change from the previous element
    return df['Revenue'].pct_change() * 100
