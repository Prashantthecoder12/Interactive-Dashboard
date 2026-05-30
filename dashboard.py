import pandas as pd
import streamlit as st
import plotly.express as px

# 1. Dashboard Ka Title
st.set_page_config(page_title="Executive Dashboard", layout="wide")
st.title("📊 Interactive Executive Dashboard")
st.markdown("This dashboard provides key insights into company performance.")

# 2. Dataset Load Karna (Dummy Data for Demo)
data = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Sales': [15000, 22000, 30000, 25000, 40000, 35000],
    'Expenses': [10000, 15000, 20000, 18000, 22000, 20000],
    'Department': ['Marketing', 'Sales', 'IT', 'Operations', 'Sales', 'Marketing']
})

# 3. Key Performance Indicators (KPIs) - Upar dikhne wale numbers
st.subheader("Key Performance Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${data['Sales'].sum()}")
col2.metric("Total Expenses", f"${data['Expenses'].sum()}")
col3.metric("Net Profit", f"${data['Sales'].sum() - data['Expenses'].sum()}")

st.divider()

# 4. Interactive Charts (Graphs)
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Trends Over Time")
    # Ek interactive Line chart
    fig_line = px.line(data, x='Month', y=['Sales', 'Expenses'], 
                       title='Monthly Sales vs Expenses', markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

with col_right:
    st.subheader("Department Performance")
    # Ek interactive Bar chart
    fig_bar = px.bar(data, x='Department', y='Sales', 
                     color='Department', title='Sales by Department')
    st.plotly_chart(fig_bar, use_container_width=True)

st.success("Dashboard successfully loaded and ready for analysis!")
