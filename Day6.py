import streamlit as st
import pandas as pd


st.title("Title")
st.sidebar.selectbox("Select",["aa","bb"])
st.set_page_config(page_title="Page Title",
                   page_icon="📊",
                   layout="wide",
                   initial_sidebar_state="collapsed")


uploaded_file=st.file_uploader("Upload your file",type=["csv"])
if uploaded_file is not None:
    data=pd.read_csv(uploaded_file)
    df=st.dataframe(data)
    
else:
    st.error("Please upload a csv file")


required_col=["Date",
    "Product",
    "Region",
    "Sales",
    "Quantity"]

missing=[col for col in required_col if col not in data.columns]

if missing:
    st.error(f"The missing columns are: {missing}")
    st.stop()

         
data['Date']=pd.to_datetime(data['Date'],errors="coerce")
data['Sales']=pd.to_numeric(data['Sales'],errors="coerce")
data['Quantity']=pd.to_numeric(data['Quantity'],errors="coerce")

data=data.dropna(subset=[
    "Date",
    "Product",
    "Region",
    "Sales",
    "Quantity"
])

region=st.sidebar.multiselect("Select region",
                              data['Region'].unique().tolist(),
                              default=data['Region'].unique().tolist())


product=st.sidebar.multiselect("Select product",
                               data['Product'].unique().tolist(),
                               default=data['Product'].unique().tolist())


fil_data=data[data['Region'].isin (region) & data['Product'].isin (product)]




data['Date']=pd.to_datetime(data['Date'],errors="coerce")

min_date=data['Date'].min().date()
max_date=data['Date'].max().date()

date_range=st.sidebar.date_input("Enter date range",
                                 value=(min_date,max_date),
                                 min_value=min_date,
                                 max_value=max_date)

if len(date_range)==2:
    start,end=date_range
    fil_data=fil_data[(fil_data["Date"].dt.date>=start) &
                      (fil_data['Date'].dt.date<=end)]
else:
    st.warning("please enter both start and end date")


st.dataframe(fil_data)


salesline=fil_data.groupby(pd.Grouper(key="Date",freq="MS"))['Sales'].sum()
st.line_chart(salesline)

csvdata=fil_data.to_csv(index=False)

st.download_button(
    label="DOWNLOAD FILE",
    data=csvdata,
    file_name="DataOutput.csv",
    mime="text/csv"
)



