import streamlit as st
import pandas as pd

st.title("Hospital Record")

st.header("Records for last 2 years")

tab1,tab2,tab3=st.tabs(["Patient information","Doctor information","Treatment information"])

with tab1:
    st.header("Patient information")
    
    if "patientinfo" not in st.session_state:
        st.session_state.patientinfo=[]

    with st.form("Patient data"):
        p_name=st.text_input("Enter patient name")
        p_age=st.number_input("Enter patient age")
        p_address=st.text_input("Enter patient address")
        p_contact=st.text_input("Enter patient contact no.")
        submitted=st.form_submit_button("Submit")
        if submitted:
            if not p_name.strip():
                st.error("Enter valid records")
            else:
            
                patient={"Name":p_name,
                    "Age":p_age,
                    "Address":p_address,
                    "Contact No.":p_contact}

                st.session_state.patientinfo.append(patient)
                st.success("Patient information is added")
        else:
            st.error("Please submit")

        
    if st.sidebar.button("Clear all patient information"):
     st.session_state.patientinfo.clear()
     st.rerun()

    p_data=pd.DataFrame(st.session_state.patientinfo)
    st.dataframe(p_data)


with tab2:
    st.header("Doctors information")
    

    if "doctor" not in st.session_state:
        st.session_state.doctor=[]

    with st.form("Doctor data"):
       d_name=st.text_input("Enter doctors name")

       d_age=st.number_input("Enter doctors age")
       d_contact=st.number_input("Enter contact no.")

       register=st.form_submit_button("Register doctor")
       if register:
           if not d_name.strip():
               st.error("Please enter valid records")
           else:
               st.success("Doctor added successfully")
       

               doctors={"Doctor Name":d_name,
                    "Age":d_age,
                    "Contact No.":d_contact}
               st.session_state.doctor.append(doctors)

       else:
            st.error("Please submit")
    if st.sidebar.button("Clear all doctor information"):
        st.session_state.doctor.clear()
        st.rerun()

    data_d=pd.DataFrame(st.session_state.doctor)
    st.dataframe(data_d)




with tab3:
    st.header("Treatment records")

    if "treatment" not in st.session_state:
        st.session_state.treatment=[]

    with st.form("Treatment information"):
        tp_name=sorted({p["Name"] for p in st.session_state.patientinfo})
        t_patient=st.selectbox("Select patient",tp_name)

        td_name=sorted({d["Doctor Name"] for d in st.session_state.doctor})
        t_doctor=st.selectbox("Select doctor",td_name)

        sub=st.form_submit_button("Submit")
        if sub:
            t_df={"Doctor name":t_doctor,
                  "Patient name":t_patient}
            st.session_state.treatment.append(t_df)
        else:
            st.error("Please submit")
       

    if st.sidebar.button("Clear all treatment records"):
        st.session_state.treatment.clear()
        st.rerun()
    data_t=pd.DataFrame(st.session_state.treatment)
    st.dataframe(data_t)





