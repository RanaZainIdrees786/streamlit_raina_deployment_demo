import streamlit as st

st.set_page_config(page_title="Deployment Test", page_icon="🚀")

st.title("Hello, World! 👋")
st.write("If you are seeing this, your Streamlit app deployment was successful!")

# Optional interactive test widget
if st.button("Click to test interactivity"):
    st.success("App is responsive and working as expected!")