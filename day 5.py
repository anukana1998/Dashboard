import streamlit as st
import pandas as pd

if "count" not in st.session_state:
    st.session_state.count=0

if st.button("add"):
    st.session_state.count+=1

st.write("count",st.session_state.count)


if "username" not in st.session_state:
    st.session_state.username=""

name=st.text_input("Enter Name:")

if st.button("Save"):
    st.session_state.username=name

st.write("name is ",st.session_state.username)



with st.form("Employee Database"):

    name=st.text_input("Enter name:")

    department=st.selectbox("Department:",["HR","Operations","Software"])

    salary=st.number_input("Enter Salary",min_value=0,max_value=10000,value=5000)

    submit=st.form_submit_button("Submit form")

if submit:
    st.write("Employee name",name)
    st.write("Department is",department)
    st.write("Salary is",salary)


def greet():
    st.session_state.message="Hello"

if "message" not in st.session_state:
    st.session_state.message=""

st.button("save",on_click=greet)
st.write(st.session_state.message)

def greeting():
    st.session_state.msg="Hello world"

if "msg" not in st.session_state:
    msg=""

st.slider("select",min_value=0,max_value=1000,value=100,on_change=greeting)

st.write(st.session_state.msg)


@st.cache_data
def load_data():
    data={"Name":["an","ab","al"],
          "Salary":[5000,1000,6000]}

    df=pd.DataFrame(data)
    return df

dfs=load_data()
st.dataframe(dfs)





