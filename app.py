import streamlit as st
from datetime import date
import random

st.set_page_config(page_title="Cloud-Based Bus Pass System")

st.title("Cloud-Based Bus Pass System")

name = st.text_input("Enter Passenger Name")
age = st.number_input("Enter Age", min_value=1, max_value=100)
source = st.text_input("Source")
destination = st.text_input("Destination")

if st.button("Generate Bus Pass"):
    
    pass_id = f"BP{random.randint(1000,9999)}"

    st.success("Bus Pass Generated Successfully!")

    st.subheader("Bus Pass Details")

    st.write("**Pass ID:**", pass_id)
    st.write("**Name:**", name)
    st.write("**Age:**", age)
    st.write("**Source:**", source)
    st.write("**Destination:**", destination)
    st.write("**Date:**", date.today())