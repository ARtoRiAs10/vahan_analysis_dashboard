# Vehicle Registration Data Analysis Dashboard

This project presents an interactive dashboard for performing **Year-over-Year (YoY) analysis** on vehicle registration data. The initial goal of live web scraping was pivoted due to technical challenges. The project now focuses on robustly parsing and analyzing a real, merged dataset created from downloaded reports.

This version is built to precisely match the feasible requirements of the original project brief, focusing on YoY growth, category filtering, and trend visualization.

## Final Features

-   **Real Data Processing:** The dashboard loads and cleans a real, complex dataset merged from multiple source files, handling diverse column structures and data types.
-   **Year-over-Year (YoY) Growth Calculation:** The core feature of the dashboard is its ability to calculate and display YoY growth for both main vehicle categories (2W, 3W, 4W) and their specific sub-classes (e.g., "MOTOR CAR", "E-RICKSHAW").
-   **Interactive Filtering:** A clean sidebar allows users to filter the entire analysis by the main vehicle category.
-   **Insightful Visualizations:**
    -   A **line chart** to visualize the registration trend by volume over the years.
    -   A **bar chart** that clearly shows the percentage of YoY growth for each year.
-   **Deep Dive Table:** A detailed table shows the YoY growth figures for every vehicle sub-class within the selected main category.
-   **AI-Powered Insights:** Integrates an AI to provide a concise analysis of the latest YoY growth trend for the selected category.

## Tech Stack
- **Data Processing & Analysis:** Python, Pandas
- **Dashboard & UI:** Streamlit
-   **Data Visualization:** Plotly
-   **AI Integration:** Hugging Face Inference API

## Setup and Run

1.  **Clone the Repository** and `cd` into it.
2.  **Create and Activate a Virtual Environment.**
3.  **Install Dependencies:** `pip install -r requirements.txt`
4.  **Configure AI Insights:** Create `dashboard/.streamlit/secrets.toml` and add your Hugging Face API token (`HF_TOKEN = "hf_..."`).
5.  **Run the App:**
    ```bash
    cd dashboard
    streamlit run app.py
    ```