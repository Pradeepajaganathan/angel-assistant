import streamlit as st
st.title("Angel Assistant - AI Daily Planner")
st.write("Hi Pradeepa! I am your best friend! Tell me your plans!")
if "plans" not in st.session_state:
    st.session_state.plans = []
plan = st.text_input("What is your plan?")
time = st.time_input("What time?")
if st.button("Add Plan"):
    if plan:
        st.session_state.plans.append((str(time), plan))
        st.success(f"Okay Pradeepa! Note panniten! {time} ku - {plan}")
st.subheader("Your Daily Plans:")
for t, p in st.session_state.plans:
    st.write(f"{t} - {p}")
st.write("Made with Love by Pradeepa - Bhavani")