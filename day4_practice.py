import streamlit as st
import pandas as pd

data={"Product":['Laptop','Mobile','Tablet','Phone'],
      "Sales":[50000,30000,20000,45000]}

df=pd.DataFrame(data)

st.title("Bar Chart")
st.bar_chart(df,x='Product',y='Sales')


data1={"Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [20000, 30000, 25000, 45000, 50000]}

df1=pd.DataFrame(data1)
st.title("Line Chart")
st.line_chart(df1,
              x='Month',
              y='Sales')




data2={"Product":['Laptop','Mobile','Tablet','Phone'],
      "Region":['North','South','East','West'],
      "Sales":[50000,30000,20000,45000],
      "Quantity":[2,3,2,2]}

df2=pd.DataFrame(data2)

Regionfl=st.sidebar.selectbox("Region",['All']+df2['Region'].unique().tolist())
Productfl=st.sidebar.selectbox("Product",["All"]+df2['Product'].unique().tolist())

if Regionfl=="All" and Productfl=="All":
    filtered_df2=df2

elif Regionfl=="All":
    filtered_df2=df2[df2['Product']==Productfl]
elif Productfl=="All":
    filtered_df2=df2[df2['Region']==Regionfl]
else:
    filtered_df2=df2[df2["Product"]==Productfl]
    filtered_df2=filtered_df2[filtered_df2['Region']==Regionfl]

st.title("Bar Chart")
st.bar_chart(filtered_df2,x='Region',y='Sales')


col1,col2=st.columns(2)

with col1:
    st.subheader("Bar Chart")
    st.bar_chart(df2,x='Product',y='Sales')

with col2:
    st.subheader("Line Chart")
    Region1=df2.groupby('Region')['Sales'].sum()
    st.bar_chart(Region1)

