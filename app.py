import streamlit as st
import re

st.set_page_config(page_title="Password Strength Analyzer")

st.title("🔐 Password Strength Analyzer")
st.write("Check password length, complexity, and uniqueness.")

password = st.text_input("Enter Password", type="password")

common_passwords = ["123456", "password", "admin", "qwerty"]

if password:
    score = 0
    suggestions = []

    if password in common_passwords:
        st.error("Very Weak - Common Password")
        st.progress(10)
        st.warning("Choose a unique password")
    else:
        if len(password) >= 8:
            score += 1
        else:
            suggestions.append("Use at least 8 characters")

        if re.search("[A-Z]", password):
            score += 1
        else:
            suggestions.append("Add uppercase letter")

        if re.search("[a-z]", password):
            score += 1
        else:
            suggestions.append("Add lowercase letter")

        if re.search("[0-9]", password):
            score += 1
        else:
            suggestions.append("Add number")

        if re.search("[@#$%^&*!]", password):
            score += 1
        else:
            suggestions.append("Add special character")

        if score <= 2:
            st.error("Weak Password")
            st.progress(30)
        elif score <= 4:
            st.warning("Medium Password")
            st.progress(70)
        else:
            st.success("Strong Password")
            st.progress(100)

        if suggestions:
            st.subheader("Suggestions")
            for s in suggestions:
                st.write("•", s)
