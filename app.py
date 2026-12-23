import streamlit as st



st.title("Employee Information dashboard")
name=st.text_input("Enter Employee name")
age=st.number_input("Enter Age",min_value=1,max_value=100)
dept=st.selectbox("Department:",["HR", "Sales", "Finance", "IT", "Marketing"])
sal=st.number_input("Enter Salary:")

if st.button("Submit"):
    if name.strip() and sal>0:
        st.success("Successfully submitted")
        st.write(name)

    else:
        st.error("please click on submit")

