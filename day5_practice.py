

import streamlit as st
import pandas as pd



st.title("Employee Registration Dashboard")

if "employees" not in st.session_state:
    st.session_state.employees = []

with st.form("employee_form"):

    name = st.text_input("Employee Name")

    age = st.number_input(
        "Age", min_value=18, max_value=65
    )

    department = st.selectbox(
        "Department",
        ["HR", "IT", "Finance", "Sales", "Marketing"]
    )

    salary = st.number_input(
        "Salary", min_value=0
    )

    submitted = st.form_submit_button("Register")

if submitted:
    if name.strip() and salary > 0:

        employee = {
            "Name": name,
            "Age": age,
            "Department": department,
            "Salary": salary
        }

        st.session_state.employees.append(employee)

        st.success("Employee Registered Successfully")

    else:
        st.error("Enter valid name and salary")

if st.sidebar.button("Clear all records"):
    st.session_state.employees.clear()
    st.rerun()

df = pd.DataFrame(st.session_state.employees)

# Complete the remaining requirements below

if not df.empty:

    dept=st.sidebar.selectbox("Department",["All","HR", "IT", "Finance", "Sales", "Marketing"])
    if dept!="All":
        fildf=df[df['Department']==dept]
    else:
        fildf=df
        
    st.dataframe(fildf)
    col1,col2,col3=st.columns(3)

    totalemp=len(fildf)
    sumsal=fildf['Salary'].sum()
    avgsal=fildf['Salary'].mean() if not fildf.empty else 0

    with col1:
        col1.metric("Total Employees",totalemp)

    with col2:
        col2.metric("Total Salary",f"{sumsal:,.2f}")

    with col3:
        col3.metric("Average Salary",f"{avgsal:,.2f}")
    if not fildf.empty:

        deptsal=fildf.groupby('Department')['Salary'].sum()
        bar=st.bar_chart(deptsal)
    else:
        st.warning("No employees in this department")

else:
    st.info("No employee data")







