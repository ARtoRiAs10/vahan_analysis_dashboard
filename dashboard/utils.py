import streamlit as st
import pandas as pd

@st.cache_data
def load_data(filepath: str):
    """
    Loads the merged vehicle registration data and performs initial cleaning.
    """
    try:
        df = pd.read_csv(filepath)
        # Clean column names by replacing spaces and special characters
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        # Ensure 'Year' is treated as a string for filtering, not a number
        df['Year'] = df['Year'].astype(str)
        return df
    except FileNotFoundError:
        st.error(f"Data file not found at '{filepath}'. Please ensure 'merged_vehicle_data.csv' exists.")
        return None

def calculate_yoy_growth(df, group_by_cols):
    """
    Calculates Year-over-Year (YoY) growth for a given DataFrame.

    Args:
        df (pd.DataFrame): The input DataFrame.
        group_by_cols (list): Columns to group by (e.g., ['Category', 'Vehicle_Class']).

    Returns:
        pd.DataFrame: A DataFrame with total registrations and YoY growth percentages.
    """

    # Group by the specified columns and Year, and sum the total registrations
    yearly_data = df.groupby(group_by_cols + ['Year'])['TOTAL'].sum().reset_index()
    yearly_data = yearly_data.sort_values(by=group_by_cols + ['Year'])
    
    # Calculate the percentage change from the previous year
    # This is the core of the YoY calculation
    yearly_data['YoY_Growth_%'] = yearly_data.groupby(group_by_cols)['TOTAL'].pct_change() * 100
    
    # Clean up the output
    yearly_data['YoY_Growth_%'] = yearly_data['YoY_Growth_%'].round(2)
    
    return yearly_data