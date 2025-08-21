import plotly.express as px

def plot_yearly_trend(df, title):
    """
    Creates a line chart showing the trend of total registrations over the years.
    """
    if df.empty:
        return None
        
    fig = px.line(
        df,
        x='Year',
        y='TOTAL',
        title=title,
        labels={'Year': 'Year', 'TOTAL': 'Total Registrations'},
        markers=True, # Add points to the line for clarity
        text='TOTAL'
    )
    fig.update_traces(texttemplate='%{text:,.0f}', textposition='top center')
    fig.update_layout(xaxis_title=None, yaxis_title="Total Registrations")
    return fig

def plot_growth_bar_chart(df, title):
    """
    Creates a bar chart to visualize the Year-over-Year growth percentage.
    """
    if df.empty:
        return None

    # We only want to plot years where growth can be calculated
    df_growth = df.dropna(subset=['YoY_Growth_%'])
    
    fig = px.bar(
        df_growth,
        x='Year',
        y='YoY_Growth_%',
        title=title,
        labels={'Year': 'Year', 'YoY_Growth_%': 'YoY Growth (%)'},
        text='YoY_Growth_%'
    )
    fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
    fig.update_layout(xaxis_title=None, yaxis_title="Growth (%)")
    return fig