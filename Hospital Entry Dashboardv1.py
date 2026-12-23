import streamlit as st
import pandas as pd

st.title("Hospital Record")

st.header("Records for last 2 years")

tab1,tab2,tab3=st.tabs(["Patient information","Doctor information","Treatment information"])

with tab1:
    st.header("Patient information")
    if "patient" not in st.session_state:
        st.session_state.patientinfo=[]
    else:
        p_name=st.text_input("Enter patient name")
        p_age=st.number_input("Enter patient age")
        p_address=st.text_input("Enter patient address")
        p_contact=st.text_input("Enter patient contact no.")

        patient={"Name":p_name,
            "Age":p_age,
            "Address":p_address,
            "Contact No.":p_contact}
        st.session_state.patientinfo.append(patient)
    p_data=pd.DataFrame(st.session_state.patientinfo)
    st.dataframe(p_data)


with tab2:
    st.header("Doctors information")

with tab3:
    st.header("Treatment records")



