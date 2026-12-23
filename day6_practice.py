import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Sales Analytics Dashboard")

st.caption(
    "Analyze sales performance across products and regions"
)

@st.cache_data
def load_data(file):

    return pd.read_csv(file)


uploaded_file = st.file_uploader(
    "Upload Sales CSV",
    type=["csv"]
)

if uploaded_file is None:

    st.info("Please upload a CSV file")

    st.stop()


# Load data
try:

    df = load_data(uploaded_file)

except Exception as e:

    st.error(f"Unable to read file: {e}")

    st.stop()


# Validate columns
required_columns = [
    "Date",
    "Product",
    "Region",
    "Sales",
    "Quantity"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    st.error(f"Missing columns: {missing_columns}")

    st.stop()


# Convert data types
df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

df["Sales"] = pd.to_numeric(
    df["Sales"], errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)


# Remove invalid records
original_count = len(df)

df = df.dropna(subset=required_columns)

removed_count = original_count - len(df)

if removed_count > 0:

    st.warning(
        f"{removed_count} invalid records removed"
    )

if df.empty:

    st.error("No valid sales records found")

    st.stop()

st.success("Dataset loaded successfully")


# ---------------------------------
# Complete the remaining tasks
# ---------------------------------

# 1. Create sidebar filters

Selected_region=st.sidebar.multiselect("Regions",df['Region'].unique().tolist(),
                                       default=df['Region'].unique().tolist())
Selected_Product=st.sidebar.multiselect("Products",df['Product'].unique().tolist(),
                                        default=df['Product'].unique().tolist())



# 2. Apply region and product filters


filtered_df=df[df["Region"].isin (Selected_region)&df['Product'].isin (Selected_Product)]

# 3. Apply date range filter


min_date=df['Date'].min().date()
max_date=df['Date'].max().date()

date_range=st.sidebar.date_input("Select date range",
                         value=(min_date,max_date),
                         min_value=min_date,
                         max_value=max_date)

if len(date_range)==2:
    start,end=date_range
    filtered_df=filtered_df[(filtered_df['Date'].dt.date>=start) &
                            (filtered_df['Date'].dt.date<=end)]
else:
    st.error("Please select both start and end dates")
    st.stop()


# 8. Handle empty filtered data

if filtered_df.empty:
    st.error("Empty")
    st.stop


# 4. Calculate four metrics

def calculates(filtereds_df):
    Total_sales=filtereds_df['Sales'].sum()
    Total_quantity=filtereds_df['Quantity'].sum()
    records=len(filtereds_df)

    Average_sales=(filtereds_df['Sales'].mean() if not filtereds_df.empty else 0)

    return(Total_sales,
           Total_quantity,
           records,
           Average_sales)

sales,qty,rcd,avg=calculates(filtered_df)

col1,col2=st.columns(2)
col3,col4=st.columns(2)

col1.metric("Total sales",f"{sales:,.2f}")
col2.metric("Total Quantity",qty)
col3.metric("Total Records",rcd)
col4.metric("Average Sales",f" {avg:,.2f}")


# 5. Create charts

left,right=st.columns(2)

with left:
    region_chart=filtered_df.groupby('Region')['Sales'].sum()
    st.header("Region wise sales")
    bar_region=st.bar_chart(region_chart)

with right:
    st.header("Product wise sales")
    product_chart=filtered_df.groupby('Product')['Sales'].sum()
    bar_chart2=st.bar_chart(product_chart)

st.header("Monthly trend")
l_chart=filtered_df.groupby(pd.Grouper(key="Date",freq="MS"))['Sales'].sum()
line_chart=st.line_chart(l_chart)

# 6. Display filtered records

st.dataframe(filtered_df)


# 7. Create download button

csv_file=filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(label="Click to download",
    data=csv_file,
    file_name="Filtered_Data.csv",
    mime="text/csv")





