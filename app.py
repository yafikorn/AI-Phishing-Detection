import streamlit as st
from detector import analyze_message

st.set_page_config(page_title="AI Phishing Detector")

st.title("AI Phishing Detection Tool")

st.write("Paste an email or message to analyze if it is phishing.")

user_input = st.text_area("Enter message here")

if st.button("Analyze"):

    if user_input.strip() == "":
        st.warning("Please enter a message.")
    else:

        with st.spinner("Analyzing..."):
            result = analyze_message(user_input)

        st.subheader("Analysis Result")
        st.write(result)