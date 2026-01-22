def generate_insights(df, metrics):
    """
    Generates human-readable financial insights and a final recommendation.
    
    Args:
        df (pd.DataFrame): DataFrame containing financial data ('Revenue', 'Expenses', 'Profit').
        metrics (dict): Dictionary containing total metrics and profit margin.
        
    Returns:
        tuple: (list of insight strings, final recommendation string)
    """
    insights = []
    
    # 1. Profit Margin Health
    margin = metrics.get('profit_margin', 0)
    if margin > 20:
        insights.append(f"Profit margin is healthy at {margin:.2f}% (Target: >20%).")
    else:
        insights.append(f"Profit margin is low at {margin:.2f}% (Target: >20%). Attention required.")
        
    # 2. Expense vs Revenue Trends
    # We'll compare the slope or total growth. A simple check is if total expense ratio increased
    # or if the latest month's expense ratio is higher than the first month.
    # Let's check if expenses are rising faster than revenue looking at the first and last month.
    if not df.empty and len(df) > 1:
        first_month = df.iloc[0]
        last_month = df.iloc[-1]
        
        rev_growth = (last_month['Revenue'] - first_month['Revenue']) / first_month['Revenue']
        exp_growth = (last_month['Expenses'] - first_month['Expenses']) / first_month['Expenses']
        
        if exp_growth > rev_growth:
            insights.append(f"Expenses are rising faster ({exp_growth*100:.1f}%) than revenue ({rev_growth*100:.1f}%). Cost control needed.")
        else:
            insights.append("Revenue growth is outpacing expense growth. Positive trend.")
            
    # 3. Revenue Consistency
    # We can check standard deviation relative to mean, or just look at the sign of changes
    if not df.empty and len(df) > 1:
        revenue_changes = df['Revenue'].pct_change().dropna()
        # If standard deviation of growth is high, it's volatile. 
        # Or simpler: are there any negative growth months?
        if (revenue_changes < 0).any():
            insights.append("Revenue trends are volatile with some months showing decline.")
        else:
            insights.append("Revenue growth is consistent with no monthly declines.")

    # Final Recommendation
    recommendation = ""
    if margin > 20 and ((not df.empty and len(df) > 1 and exp_growth <= rev_growth) or df.empty):
         recommendation = "Recommendation: Maintain current operational strategy and explore expansion opportunities."
    else:
         recommendation = "Recommendation: Review operational costs immediately and identify areas for efficiency improvements."

    return insights, recommendation
