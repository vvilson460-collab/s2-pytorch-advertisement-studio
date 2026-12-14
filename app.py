
import streamlit as st
import torch
import requests
from PIL import Image, ImageDraw, ImageFont
import io
import textwrap

st.set_page_config(
    page_title="S² AI Advertisement Studio",
    page_icon="✨",
    layout="wide"
)

WORKER_URL = "https://s2-ad-creator-api.vaglobalexport.workers.dev/generate-image"

# ---------- BRAND DESIGN ----------

st.markdown("""
<style>
.stApp {
    background: #f4f6f5;
}
.main-title {
    background: linear-gradient(120deg,#004C4C,#087777);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
}
.stButton>button {
    background: #004C4C;
    color: white;
    width: 100%;
    border-radius: 10px;
    font-weight: bold;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-title">
<h1>S² CREATIVE ADVERTISEMENT STUDIO</h1>
<h3>Your Partner for Protection & Growth</h3>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------- SERVICES ----------

services = {
    "Loans": [
        "Home Loan",
        "Personal Loan",
        "Business Loan"
    ],
    "Insurance": [
        "Health Insurance",
        "Life Insurance",
        "General Insurance"
    ],
    "Real Estate": [
        "Residential Plots",
        "Commercial Properties",
        "Agricultural Lands"
    ],
    "Wealth Planning": [
        "Financial Planning",
        "Investment Planning",
        "Wealth Management"
    ],
    "Interior & Marble": [
        "Interior Design",
        "Marble Flooring",
        "Home Interior"
    ],
    "Digital Marketing": [
        "Social Media Marketing",
        "Business Promotion",
        "Digital Advertising"
    ]
}

st.subheader("1. Advertisement Details")

col1, col2 = st.columns(2)

with col1:
    service = st.selectbox(
        "Select Service",
        list(services.keys())
    )

    subservice = st.selectbox(
        "Select Category",
        services[service]
    )

    language = st.selectbox(
        "Advertisement Language",
        ["English", "Tamil", "Tanglish"]
    )

with col2:
    heading = st.text_input(
        "Advertisement Heading",
        value=subservice
    )

    offer = st.text_input(
        "Offer / Price",
        placeholder="Enter your offer or price"
    )

    cta = st.text_input(
        "Call To Action",
        value="Contact Us Today"
    )

details = st.text_area(
    "Advertisement Description",
    placeholder="Enter benefits and important details..."
)

st.markdown("---")

# ---------- AI IMAGE GENERATION ----------

st.subheader("2. AI Advertisement Image")

st.write(
    "Generate a professional image based on your selected service."
)

if "ai_image" not in st.session_state:
    st.session_state.ai_image = None

if st.button("GENERATE AI IMAGE"):

    with st.spinner("AI image is generating... Please wait."):

        try:
            response = requests.post(
                WORKER_URL,
                json={
                    "service": service,
                    "subService": subservice
                },
                timeout=120
            )

            if response.ok:
                st.session_state.ai_image = response.content
                st.success("AI image generated successfully!")
            else:
                st.error(
                    "Image generation failed: "
                    + response.text[:500]
                )

        except requests.exceptions.RequestException as e:
            st.error("Connection error: " + str(e))

if st.session_state.ai_image:
    st.image(
        st.session_state.ai_image,
        caption="AI Generated Advertisement Image",
        use_container_width=True
    )

st.markdown("---")

# ---------- POSTER DESIGN ----------

def get_font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    ]

    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except:
            pass

    return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    current = ""

    for word in words:
        test = (current + " " + word).strip()

        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


def create_poster():

    W, H = 1080, 1350

    poster = Image.new("RGB", (W, H), "#004C4C")
    draw = ImageDraw.Draw(poster)

    gold = "#B87333"
    white = "#FFFFFF"
    dark = "#003B3B"

    # Background panel
    draw.rectangle((0, 0, W, 180), fill=dark)
    draw.rectangle((0, 0, W, 14), fill=gold)

    # Brand
    draw.text(
        (55, 28), "S²",
        font=get_font(76, True),
        fill=gold
    )

    draw.text(
        (190, 45),
        "INVESTMENT & DIGITAL MARKETING",
        font=get_font(29, True),
        fill=white
    )

    draw.text(
        (190, 92),
        "Your Partner for Protection & Growth",
        font=get_font(22),
        fill=gold
    )

    # Main image area
    if st.session_state.ai_image:

        photo = Image.open(
            io.BytesIO(st.session_state.ai_image)
        ).convert("RGB")

        photo.thumbnail((W, 690))

        image_bg = Image.new(
            "RGB", (W, 690), "#FFFFFF"
        )

        x = (W - photo.width) // 2
        y = (690 - photo.height) // 2

        image_bg.paste(photo, (x, y))
        poster.paste(image_bg, (0, 180))

    else:
        draw.rectangle(
            (0, 180, W, 870),
            fill="#176B68"
        )

        draw.text(
            (180, 470),
            "YOUR ADVERTISEMENT IMAGE",
            font=get_font(42, True),
            fill=white
        )

    # Text section
    draw.rectangle(
        (0, 870, W, 1350),
        fill="#F4F6F5"
    )

    draw.rectangle(
        (0, 870, W, 885),
        fill=gold
    )

    title_font = get_font(48, True)
    body_font = get_font(27)
    offer_font = get_font(36, True)

    title = heading or subservice

    y = 915

    for line in wrap_text(draw, title, title_font, 960)[:2]:
        draw.text(
            (55, y), line,
            font=title_font,
            fill=dark
        )
        y += 60

    # Offer badge
    if offer:
        draw.rounded_rectangle(
            (55, y + 8, 1025, y + 83),
            radius=18,
            fill=gold
        )

        draw.text(
            (80, y + 23),
            offer[:45],
            font=offer_font,
            fill=white
        )

        y += 110

    # Description
    for line in wrap_text(
        draw, details, body_font, 950
    )[:3]:
        draw.text(
            (60, y), line,
            font=body_font,
            fill=dark
        )
        y += 42

    # CTA
    draw.rounded_rectangle(
        (55, 1190, 1025, 1260),
        radius=18,
        fill=dark
    )

    draw.text(
        (85, 1207),
        cta[:45],
        font=get_font(34, True),
        fill=white
    )

    # Footer
    draw.text(
        (55, 1290),
        "S² INVESTMENT & DIGITAL MARKETING",
        font=get_font(21, True),
        fill=dark
    )

    draw.rectangle(
        (0, 1335, W, 1350),
        fill=gold
    )

    return poster


# ---------- CREATE POSTER ----------

st.subheader("3. Create Your Advertisement Poster")

if st.button("CREATE PROFESSIONAL S² POSTER"):

    if not st.session_state.ai_image:
        st.warning("First generate your AI image.")
    else:
        poster = create_poster()

        st.session_state.final_poster = poster

        st.success("Your poster is ready!")

if "final_poster" in st.session_state:

    st.image(
        st.session_state.final_poster,
        caption="S² Professional Advertisement",
        use_container_width=True
    )

    output = io.BytesIO()

    st.session_state.final_poster.save(
        output,
        format="PNG"
    )

    st.download_button(
        "DOWNLOAD HD POSTER",
        data=output.getvalue(),
        file_name="S2_Professional_Advertisement.png",
        mime="image/png"
    )

# ---------- SYSTEM ----------

with st.expander("PyTorch System Information"):
    st.write("PyTorch Version:", torch.__version__)
    st.write("Device: CPU")
    st.write("Tensor Test:", torch.tensor([1, 2, 3]))

st.markdown("---")

st.caption(
    "© S² Investment & Digital Marketing"
            )

