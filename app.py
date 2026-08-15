from altair import Transform
import streamlit as st 
from PIL import Image

st.set_page_config( 
    page_title="Pretty Muscle",
    page_icon="💫💖💪",
    layout="wide"
)

# logo
col1, col2, co13 = st.columns([1, 3, 1])

with col2:
    logo = Image.open("images/Logo.png")
    st.image(logo, width=650)

# Title & Tagline
st.markdown(
    """
    <h2 style="text-align: center; color: #B57EDC: width: 100;">
    Strong. Confident. Beautiful. 
    </h2>
    """,
    unsafe_allow_html=True
)

# Hero Photo
hero_col1, hero_col2, hero_col3 = st.columns([2, 3, 2])

with hero_col2:
             hero = Image.open("images/Hero.jpg")
             st.image(hero, width=500)

# Welcome Text

wave_title = "Your Interactive Training Guide"
wave_html = "".join(f'<span class="wave-letter" style="animation-delay: {i * 0.05}s;">{letter}<span>' for i, letter in enumerate(wave_title))
st.markdown(""")
<style>
@keyframes letterWave {
    0%  {  Transform: rotate(0deg);}
    35% {  transform: rotate(-10deg); }
    70% {  transform: rotate(10deg); }
    100% { transform: rotate(0deg); }
}
    .guide-title {
    color: #E8D*FF;
    text-align: center;
    width: 100%;
    display: block;
    }
.wave-letter {
    display: inline-block;
    animation: letterWave 0.6s ease-in-out 1:
    }
</style>

<h2 class="guide-title">
   Your Interactive Training Guide
    </h2>    
""", unsafe_allow_html=True)

st.write("This 12-week progressive strength training program is designed to help you build lean muscle, confidence, and healthy habits- one workout at a time!")


col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    if st.button("Let's Get Started💫💖💪"):
        st.success("Welcome! Week 1 is coming next...")

    st.divider()

    st.header("Inside Pretty Muscle💫💖💪")

    st.write("📅12-Week Progresive Program")
    st.write("🏋️Exercise Library")
    st.write("🍎Nutrition Guidance")
    st.write("📉Progress Tracker")
    st.write("💭AI Coach (Coming Soon)")