
import streamlit as st
import torch

st.set_page_config(
    page_title="S² AI Advertisement Studio",
    page_icon="✨",
    layout="wide"
)

st.title("S² AI Advertisement Studio")
st.subheader("Your Partner for Protection & Growth")

st.write("Welcome to your AI-powered advertisement studio.")

st.markdown("---")

service = st.selectbox(
    "Select Your Service",
    [
        "Loans",
        "Insurance",
        "Real Estate",
        "Wealth Planning",
        "Interior & Marble",
        "Digital Marketing"
    ]
)

language = st.selectbox(
    "Select Language",
    ["English", "Tamil", "Tanglish"]
)

heading = st.text_input("Advertisement Heading")
offer = st.text_input("Offer / Price")
details = st.text_area("Advertisement Details")

if st.button("Create Advertisement"):
    st.success("Your S² advertisement details are ready!")

st.markdown("---")
st.caption("S² Investment & Digital Marketing")

with st.expander("PyTorch Status"):
    st.write("PyTorch Version:", torch.__version__)
    st.write("CPU Available:", torch.tensor([1, 2, 3]))
  
