import streamlit as st
from utils import load_data, calculate_yoy_growth
from plotting import plot_yearly_trend, plot_growth_bar_chart
from ai_insights import generate_insights

# --- Page Configuration ---
st.set_page_config(layout="wide", page_title="Vahan YoY Analysis Dashboard", page_icon="📈")
st.title("📈 Vahan Vehicle Registration Dashboard")
st.subheader("Year-over-Year (YoY) Growth Analysis")

# --- Load Data ---
df = load_data('../data/vehicle_registrations.csv')

if df is not None:
    # --- Sidebar Filters ---
    st.sidebar.header("Dashboard Filters")
    
    # Filter by main vehicle category (2W, 3W, 4W)
    selected_category = st.sidebar.selectbox(
        "Select Vehicle Category", 
        sorted(df['Category'].unique())
    )
    
    # --- NEW: Year Selection Filter ---
    # Get a sorted list of available years
    available_years = sorted(df['Year'].unique(), reverse=True)
    selected_years = st.sidebar.multiselect(
        "Select Year(s)",
        options=available_years,
        default=available_years  # Default to all years selected
    )

    # --- Data Filtering Logic ---
    # 1. Filter by category for historical trend plots
    df_category_filtered = df[df['Category'] == selected_category].copy()
    
    # 2. Filter by selected years for KPIs and tables
    if selected_years:
        df_fully_filtered = df_category_filtered[df_category_filtered['Year'].isin(selected_years)].copy()
    else:
        # If no year is selected, show an empty state
        df_fully_filtered = df_category_filtered[df_category_filtered['Year'] == ''] # Creates an empty df

    # --- Main Page Content ---
    st.header(f"Analysis for: {selected_category} Vehicles")
    
    if not selected_years:
        st.warning("Please select at least one year from the sidebar to view the analysis.")
    else:
        # --- Calculate YoY Growth on the category-filtered data ---
        yoy_by_category = calculate_yoy_growth(df_category_filtered, group_by_cols=['Category'])
        yoy_by_class = calculate_yoy_growth(df_category_filtered, group_by_cols=['Category', 'Vehicle_Class'])

        # --- KPIs (Based on selected years) ---
        kpi_data = yoy_by_category[yoy_by_category['Year'].isin(selected_years)]
        if not kpi_data.empty:
            total_regs_selection = kpi_data['TOTAL'].sum()
            avg_yoy_growth_selection = kpi_data['YoY_Growth_%'].mean()
            
            kpi1, kpi2 = st.columns(2)
            kpi1.metric(f"Total Registrations (in selection)", f"{total_regs_selection:,.0f}")
            kpi2.metric(f"Average YoY Growth (in selection)", f"{avg_yoy_growth_selection:.2f}%")
        
        st.markdown("---")

        # --- Visualizations (Showing full historical context) ---
        st.header("Historical Trends")
        plot_col1, plot_col2 = st.columns(2)
        with plot_col1:
            st.plotly_chart(plot_yearly_trend(yoy_by_category, "Total Registrations Trend by Year"), use_container_width=True)
        with plot_col2:
            st.plotly_chart(plot_growth_bar_chart(yoy_by_category, "YoY Growth (%) by Year"), use_container_width=True)

        st.markdown("---")
        
        # --- Deep Dive into Vehicle Sub-Classes (Filtered by selected years) ---
        st.header(f"Deep Dive for Selected Year(s): {', '.join(selected_years)}")
        
        # Filter the detailed growth table by the selected years
        yoy_by_class_filtered = yoy_by_class[yoy_by_class['Year'].isin(selected_years)]
        st.dataframe(yoy_by_class_filtered)
        
        st.markdown("---")

        # --- AI Insights (Based on selected years) ---
        st.header("🤖 AI-Powered Insights")
        st.info("The AI will analyze the overall trend for the selected category and year(s).")
        if st.button("Generate AI Insights"):
            with st.spinner("AI is analyzing the YoY growth trend..."):
                # Pass the selected years to the AI function
                insights = generate_insights(yoy_by_category, selected_category, selected_years)
                st.markdown(insights)

else:
    st.error("Dashboard could not be loaded. Please ensure 'data/merged_vehicle_data.csv' exists and is correctly formatted.")