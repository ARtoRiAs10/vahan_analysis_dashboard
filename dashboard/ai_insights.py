import streamlit as st
import pandas as pd
from huggingface_hub import InferenceClient

MODEL_NAME = "deepseek-ai/DeepSeek-V3.1"

def format_data_for_prompt(yoy_df: pd.DataFrame, category: str, selected_years: list):
    """Summarizes the YoY growth data for the AI, considering the selected years."""
    
    # Further filter the calculated growth data for the user's selected years
    df_filtered = yoy_df[yoy_df['Year'].isin(selected_years)]
    
    if df_filtered.empty:
        return f"No Year-over-Year growth data available for the '{category}' category in the selected year(s): {', '.join(selected_years)}."
    
    # Calculate aggregate metrics for the selection
    avg_growth = df_filtered['YoY_Growth_%'].mean()
    total_regs = df_filtered['TOTAL'].sum()
    
    # Create a string for the years being analyzed
    year_str = f"the year {selected_years[0]}" if len(selected_years) == 1 else f"the years {', '.join(selected_years)}"

    summary = f"""
    Here is a data summary for **{category}** vehicles, focusing on **{year_str}**:

    - **Total Registrations in this period**: {total_regs:,.0f}
    - **Average Year-over-Year (YoY) Growth**: The category saw an average growth of **{avg_growth:.2f}%** across the selected period.
    """
    return summary.strip()

def generate_insights(yoy_df: pd.DataFrame, category: str, selected_years: list):
    """Generates investment insights based on YoY growth for the selected years."""
    try:
        hf_token = st.secrets["HF_TOKEN"]
    except KeyError:
        return "Error: Hugging Face API token not configured."

    client = InferenceClient(model=MODEL_NAME, token=hf_token)
    data_summary = format_data_for_prompt(yoy_df, category, selected_years)

    user_message = f"""
    You are a financial analyst. Based ONLY on the data summary below, provide a short, bulleted list of key investment insights. Focus on the YoY growth figure for the specified period.

    **Data Summary:**
    {data_summary}
    """
    messages = [{"role": "user", "content": user_message}]
    
    try:
        response = ""
        for chunk in client.chat_completion(messages=messages, max_tokens=300, stream=True):
            if chunk.choices and chunk.choices[0].delta.content:
                response += chunk.choices[0].delta.content
        return response
    except Exception as e:
        return f"An error occurred while contacting the AI model: {e}"