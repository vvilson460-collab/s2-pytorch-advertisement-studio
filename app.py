

import streamlit as st
import torch
from PIL import Image, ImageDraw, ImageFont
import io

st.set_page_config(
    page_title="S² AI Advertisement Studio",
    page_icon="✨",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #f5f7f6;
}
.main-title {
    background: #004C4C;
    color: white;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}
.stButton>button {
    background: #004C4C;
    color: white;
    border-radius: 10px;
    width: 100%;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-title">
<h1>S² AI ADVERTISEMENT STUDIO</h1>
<p>Your Partner for Protection & Growth</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.subheader("Create Your Professional Advertisement")

services = {
    "Loans": ["Home Loan", "Personal Loan", "Business Loan"],
    "Insurance": ["Health Insurance", "Life Insurance", "General Insurance"],
    "Real Estate": ["Residential Plots", "Commercial Properties", "Agricultural Lands"],
    "Wealth Planning": ["Financial Planning", "Investment Planning", "Wealth Management"],
    "Interior & Marble": ["Interior Design", "Marble Flooring", "Home Interior"],
    "Digital Marketing": ["Social Media Marketing", "Business Promotion", "Digital Advertising"]
}

col1, col2 = st.columns(2)

with col1:
    service = st.selectbox("Select Service", list(services.keys()))
    subservice = st.selectbox("Select Category", services[service])
    language = st.selectbox("Language", ["English", "Tamil", "Tanglish"])

with col2:
    heading = st.text_input("Advertisement Heading")
    offer = st.text_input("Offer / Price")
    cta = st.text_input("Call To Action", "Contact Us Today")

details = st.text_area("Advertisement Details")

uploaded = st.file_uploader(
    "Upload Advertisement Background Image",
    type=["png", "jpg", "jpeg"]
)

st.markdown("---")

if st.button("CREATE S² POSTER"):

    width, height = 1080, 1350

    poster = Image.new("RGB", (width, height), "#004C4C")
    draw = ImageDraw.Draw(poster)

    draw.rectangle(
        (25, 25, width-25, height-25),
        outline="#B87333",
        width=12
    )

    try:
        title_font = ImageFont.truetype("DejaVuSans-Bold.ttf", 65)
        body_font = ImageFont.truetype("DejaVuSans.ttf", 36)
    except:
        title_font = ImageFont.load_default()
        body_font = ImageFont.load_default()

    if uploaded:
        photo = Image.open(uploaded).convert("RGB")
        photo.thumbnail((850, 650))
        poster.paste(photo, (115, 300))

    draw.text((70, 75), "S²", fill="#B87333", font=title_font)
    draw.text((70, 175), "INVESTMENT & DIGITAL MARKETING",
              fill="white", font=body_font)

    draw.text((70, 1000), heading or subservice,
              fill="#FFFFFF", font=title_font)

    draw.text((70, 1090), offer,
              fill="#B87333", font=body_font)

    draw.text((70, 1170), cta,
              fill="white", font=body_font)

    draw.text((70, 1260),
              "Your Partner for Protection & Growth",
              fill="white", font=body_font)

    st.image(poster, caption="S² Advertisement Poster",
             use_container_width=True)

    output = io.BytesIO()
    poster.save(output, format="PNG")

    st.download_button(
        "DOWNLOAD HD POSTER",
        data=output.getvalue(),
        file_name="S2_Advertisement.png",
        mime="image/png"
    )

st.markdown("---")

with st.expander("PyTorch System Information"):
    st.write("PyTorch Version:", torch.__version__)
    st.write("Device: CPU")
    st.write("Tensor Test:", torch.tensor([1, 2, 3]))

st.caption("© S² Investment & Digital Marketing")
