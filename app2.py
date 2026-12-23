import streamlit as st

st.title("Title1")
st.sidebar.title("sidebartitle")
s=st.sidebar.selectbox("Select:",["AM","AN","VI"])

st.write("selected:",s)

col1,col2,col3=st.columns(3)

col1=st.metric("sales","45k")
col2=st.metric("total","78k")
# col3=st.metric("junk","56k")

# left,right=st.columns([2,1])

# with left:
#     st.title("title1")
#     st.write("chart1")

# with right:
#     st.title("title2")
#     st.write("chart2")


tab1,tab2,tab3=st.tabs(['sales','customer','analysis'])
with tab1:
    st.header("tab1")

with tab2:
    st.title("tab2")

with tab3:
    st.write("tab3")


with st.expander('expanded'):
    st.write("expanded view")


show_details=st.checkbox("show")

if show_details:
    st.write("name is customer")

payment=st.radio(
    'payment',['cash','atm','upi']
)

date=st.date_input("enter date")
st.write('date is:',date)
st.write('payment:',payment)
