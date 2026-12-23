import streamlit as st
import pandas as pd

st.title("Sales Analytics Dashboard")

# Sales data
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Phone", "Laptop", "Mobile"],
    "Region": ["North", "South", "East", "West", "South", "North"],
    "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"],
    "Sales": [50000, 30000, 20000, 45000, 60000, 35000],
    "Quantity": [2, 3, 2, 2, 3, 4]
}

df = pd.DataFrame(data)

# Sidebar filter
region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + df["Region"].unique().tolist()
)


fil_prod=st.sidebar.selectbox("Select Product",
                              ['All','Laptop','Mobile','Phone','Tablet'])



# Filter
if region == "All" and fil_prod=='All':
    filtered_df = df
elif fil_prod=="All":
    filtered_df = df[df["Region"] == region]
elif region=='All':
    filtered_df = df[df["Product"] == fil_prod]
else:
    filtered_df = df[df["Product"] == fil_prod]
    filtered_df=filtered_df[filtered_df['Region']==region]

# Metrics
total_sales = filtered_df["Sales"].sum()
total_orders = len(filtered_df)

col1, col2 = st.columns(2)

col1.metric("Total Sales", f"₹{total_sales:,}")
col2.metric("Total Records", total_orders)

# Charts
st.subheader("Sales by Product")

product_sales = filtered_df.groupby("Product")["Sales"].sum()

st.bar_chart(product_sales)

st.subheader("Monthly Sales Trend")

monthly_sales = filtered_df.groupby("Month")["Sales"].sum()

st.line_chart(monthly_sales)

# Data
st.subheader("Sales Records")

st.dataframe(filtered_df)




