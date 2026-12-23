import streamlit as st
import pandas as pd

st.title("Table")

data={"Product":['Laptop','Mobile','Tablet','Phone'],
      "Region":['North','South','East','West'],
      "Sales":[50000,30000,20000,45000],
      "Quantity":[2,3,2,2]}

df=pd.DataFrame(data)

st.subheader("Data Region wise")
st.dataframe(df)



Total_sales=df['Sales'].sum()
Total_qty=df['Quantity'].sum()
length=len(df)

col1,col2,col3=st.columns(3)

with col1:
    st.metric('Total Sales',f"{Total_sales:,}")

with col2:
    st.metric('Total Quantity',Total_qty)

with col3:
    st.metric('No. of Products',length)


selected_region=st.selectbox("Region",['All','North','South','East','West'])

if selected_region=='All':
    filtered_df=df
else:
    filtered_df=df[df['Region']==selected_region]

st.subheader("Filtered Sales Record")
st.dataframe(filtered_df)


df['Category']=['Electronics','Accesories','Accesories','Electronics']
Prod=st.selectbox("Product",['All','Laptop','Mobile','Tablet','Phone'])

if Prod=='All':
    filtered_df_prod=df
else:
    filtered_df_prod=df[df['Product']==Prod]


Prod_sum=filtered_df_prod['Sales'].sum()

Product_Sales=st.metric('Sales by Product',f"{Prod_sum:,}")

st.subheader('Filtered Product Data')
st.dataframe(filtered_df_prod)
