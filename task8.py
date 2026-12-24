import streamlit as st
import datetime as dt

st.title(" Nile View Hotel Reservation")

st.header(" Room Prices per Night (in EGP)")
st.write("- **Single Room:** 800 EGP")
st.write("- **Double Room:** 1400 EGP")
st.write("- **Triple Room:** 1800 EGP")

from_date = st.date_input(
    label="From Date (Start of Stay)"
)

to_date = st.date_input(
    label="To Date (End of Stay)"
)