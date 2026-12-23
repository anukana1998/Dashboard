import streamlit as st

st.title("**Sales Analytics Dashboard**")
st.sidebar.selectbox('Region',["North","South", "East", "West"])
st.sidebar.selectbox('year',['2024', '2025', '2026'])
col1,col2,col3=st.columns(3)
with col1:
    st.metric('Total Sales','50k')
with col2:
    st.metric('Orders','20k')
with col3:
    st.metric('Customers','100')

Sales, Products,Customers=st.tabs(['Sales', 'Products','Customers'])

check=st.checkbox("Check")
if check:
    st.write("checkbox clicked")


reporting=st.sidebar.radio("frequency:",['Monthly', 'Quarterly', 'Yearly'])
st.write("reporting_period:",reporting)