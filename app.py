import streamlit as st
from fpdf import FPDF
import tempfile
import os

# 1. Page Configuration (Wide Layout)
st.set_page_config(page_title="Pro CV Builder 🚀", page_icon="📄", layout="wide")

# 2. 🌟 3D CV Building Animated Background & UI CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif !important;
    }
    
    /* මුළු පසුබිමම Transparent කරනවා අපේ Animation එක පේන්න */
    .stApp {
        background-color: transparent !important;
    }
    
    /* 🌟 The Animated Background Container (පිටිපස්සේ තියෙන කොටස) */
    .animated-bg {
        position: fixed;
        top: 0; left: 0; width: 100vw; height: 100vh;
        background-color: #f1f5f9; /* ලා අළු පාට පසුබිමක් */
        z-index: -999; /* ඇප් එකට පිටිපස්සටම යවනවා */
        overflow: hidden;
        pointer-events: none; /* Click කරද්දි බාධාවක් නොවෙන්න */
    }

    /* 📄 පාවෙන CV කොළය 1 (දකුණු පැත්තේ) */
    .cv-paper {
        position: absolute; top: 50%; left: 80%;
        transform: translate(-50%, -50%) rotate(12deg);
        width: 300px; height: 420px;
        background: white; border-radius: 10px;
        box-shadow: 0 30px 60px rgba(0,0,0,0.1);
        padding: 30px; opacity: 0.6;
    }

    /* 📄 පාවෙන CV කොළය 2 (වම් පැත්තේ - පොඩියට) */
    .cv-paper-2 {
        position: absolute; top: 40%; left: 15%;
        transform: translate(-50%, -50%) rotate(-10deg) scale(0.8);
        width: 300px; height: 420px;
        background: white; border-radius: 10px;
        box-shadow: 0 20px 50px rgba(0,0,0,0.08);
        padding: 30px; opacity: 0.4;
    }

    /* 🎨 CV එක හැදෙන Animations */
    @keyframes drawLine {
        0% { width: 0; opacity: 0; }
        20% { opacity: 1; }
        100% { width: var(--target-width); opacity: 1; }
    }
    @keyframes popIn {
        0% { transform: scale(0); opacity: 0; }
        100% { transform: scale(1); opacity: 1; }
    }

    /* CV එක ඇතුලේ තියෙන කොටස් (Lines & Picture) */
    .anim-pic {
        width: 50px; height: 50px; border-radius: 50%;
        background: #e2e8f0; margin-bottom: 20px;
        animation: popIn 3s infinite alternate ease-in-out;
    }
    .anim-line {
        height: 10px; background: #e2e8f0; border-radius: 5px; margin-bottom: 12px;
        --target-width: 100%;
        animation: drawLine 3s infinite alternate ease-in-out;
    }
    .anim-name { background: #e63946; height: 14px; --target-width: 70%; animation-delay: 0.2s; }
    .anim-title { background: #cbd5e1; --target-width: 50%; animation-delay: 0.4s; }
    .anim-text-1 { --target-width: 90%; animation-delay: 0.8s; margin-top: 25px;}
    .anim-text-2 { --target-width: 80%; animation-delay: 1.0s; }
    .anim-text-3 { --target-width: 60%; animation-delay: 1.2s; }

    /* 🌟 Main Content Area (Animation එක උඩින් විස්තර පේන්න සුදු Background එකක් දෙනවා) */
    .block-container {
        max-width: 1200px !important;
        padding-top: 2rem !important;
        background: rgba(255, 255, 255, 0.9) !important; /* පිටිපස්ස පේන වීදුරුවක් වගේ */
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        margin-top: 20px; margin-bottom: 20px;
        position: relative; z-index: 1;
    }

    h1 { color: #000000 !important; font-weight: 800 !important; font-size: 3.5rem !important; margin-bottom: 0.5rem !important; text-align: center;}
    h2, h3 { color: #111111 !important; font-weight: 700 !important; }

    /* 🏷️ Labels - Bold & Large */
    label {
        font-weight: 700 !important;
        color: #1a1a2e !important;
        font-size: 1.1rem !important;
        letter-spacing: 0.3px !important;
        margin-bottom: 4px !important;
    }

    /* 🔲 Input Fields - Bigger, Premium look */
    div[data-baseweb="input"] > div,
    div[data-baseweb="textarea"] > div,
    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border-radius: 14px !important;
        border: 2.5px solid #cbd5e1 !important;
        padding: 10px 18px !important;
        transition: all 0.35s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        box-shadow: 0 4px 10px rgba(0,0,0,0.04) !important;
    }
    /* Text inside inputs - bigger & readable */
    input, textarea {
        font-size: 1.15rem !important;
        font-weight: 500 !important;
        color: #111 !important;
    }
    /* Hover on input → subtle red glow + lift */
    div[data-baseweb="input"] > div:hover,
    div[data-baseweb="textarea"] > div:hover,
    div[data-baseweb="select"] > div:hover {
        border-color: #e63946 !important;
        box-shadow: 0 6px 18px rgba(230, 57, 70, 0.12) !important;
        transform: translateY(-3px) !important;
    }
    /* Focus → stronger red ring */
    div[data-baseweb="input"] > div:focus-within,
    div[data-baseweb="textarea"] > div:focus-within,
    div[data-baseweb="select"] > div:focus-within {
        border-color: #e63946 !important;
        box-shadow: 0 0 0 5px rgba(230, 57, 70, 0.18) !important;
        transform: translateY(-4px) !important;
    }

    /* 🎯 Section Headers - Red left bar + slide-in animation */
    .section-header {
        font-size: 1.5rem;
        font-weight: 800;
        color: #1a1a2e;
        margin: 1.2rem 0 1rem 0;
        padding: 8px 0 8px 16px;
        border-left: 6px solid #e63946;
        border-radius: 0 8px 8px 0;
        background: linear-gradient(90deg, rgba(230,57,70,0.07) 0%, transparent 100%);
        animation: slideInLeft 0.45s ease-out;
    }
    @keyframes slideInLeft {
        from { opacity: 0; transform: translateX(-30px); }
        to   { opacity: 1; transform: translateX(0); }
    }

    /* 📂 Expander - Premium card with hover float */
    div[data-testid="stExpander"] {
        border-radius: 16px !important;
        border: 2.5px solid #e2e8f0 !important;
        box-shadow: 0 4px 14px rgba(0,0,0,0.05) !important;
        background-color: #ffffff !important;
        margin-bottom: 22px !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    }
    div[data-testid="stExpander"]:hover {
        border-color: #e63946 !important;
        box-shadow: 0 12px 30px rgba(230, 57, 70, 0.14) !important;
        transform: translateY(-4px) !important;
    }
    /* Expander title text - bold & larger */
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] details > summary {
        font-size: 1.2rem !important;
        font-weight: 800 !important;
        color: #1a1a2e !important;
        padding: 12px 16px !important;
    }

    /* Tabs - Bold & Clean */
    button[data-baseweb="tab"],
    button[data-baseweb="tab"] p,
    button[data-baseweb="tab"] span {
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        padding: 0.75rem 1.5rem !important;
        border-radius: 12px 12px 0 0 !important;
        transition: all 0.3s ease !important;
        letter-spacing: 0.2px !important;
        color: #1a1a2e !important;
        font-family: 'Poppins', sans-serif !important;
    }
    button[data-baseweb="tab"][aria-selected="true"],
    button[data-baseweb="tab"][aria-selected="true"] p,
    button[data-baseweb="tab"][aria-selected="true"] span {
        background-color: #e63946 !important;
        color: #ffffff !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        transform: translateY(-5px) !important;
        box-shadow: 0 8px 18px rgba(230, 57, 70, 0.35) !important;
        border-radius: 12px !important;
        letter-spacing: 0.3px !important;
    }
    button[data-baseweb="tab"]:hover:not([aria-selected="true"]),
    button[data-baseweb="tab"]:hover:not([aria-selected="true"]) p,
    button[data-baseweb="tab"]:hover:not([aria-selected="true"]) span {
        background-color: rgba(230, 57, 70, 0.08) !important;
        color: #e63946 !important;
        transform: translateY(-3px) !important;
    }
    div[data-baseweb="tab-highlight"] { display: none !important; }
    div[data-baseweb="tab-list"] { gap: 12px; border-bottom: 3px solid #e63946 !important; padding-bottom: 10px; }

    /* Buttons & Cards */
    .stButton>button { background: linear-gradient(135deg, #e63946 0%, #ba1826 100%); color: white !important; border-radius: 12px; transition: all 0.4s ease; border: none; padding: 18px 30px; font-weight: 800; font-size: 1.3rem !important; width: 100%; box-shadow: 0 10px 20px rgba(230, 57, 70, 0.3); text-transform: uppercase; }
    .stButton>button:hover { transform: translateY(-5px) scale(1.02); box-shadow: 0 15px 25px rgba(214, 40, 40, 0.5); }
    div[data-testid="stFileUploader"] { border: 3px dashed #e63946 !important; border-radius: 15px !important; background-color: #fff0f0 !important; text-align: center; transition: 0.3s; }
    .cv-card { background: white; border: 2px solid #ddd; border-radius: 8px; padding: 10px; height: 120px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); text-align: center; font-size: 0.8rem; }
    .cv-card:hover { border-color: #e63946; transform: scale(1.05); transition: 0.3s; }
</style>

<div class="animated-bg">
    <div class="cv-paper">
        <div class="anim-pic"></div>
        <div class="anim-line anim-name"></div>
        <div class="anim-line anim-title"></div>
        <div class="anim-line anim-text-1"></div>
        <div class="anim-line anim-text-2"></div>
        <div class="anim-line anim-text-3"></div>
        <div class="anim-line anim-text-1" style="animation-delay: 1.6s;"></div>
        <div class="anim-line anim-text-2" style="animation-delay: 1.8s;"></div>
    </div>
    <div class="cv-paper-2">
        <div class="anim-pic" style="animation-delay: 0.5s;"></div>
        <div class="anim-line anim-name" style="animation-delay: 0.7s;"></div>
        <div class="anim-line anim-title" style="animation-delay: 0.9s;"></div>
        <div class="anim-line anim-text-1" style="animation-delay: 1.3s;"></div>
        <div class="anim-line anim-text-2" style="animation-delay: 1.5s;"></div>
        <div class="anim-line anim-text-3" style="animation-delay: 1.7s;"></div>
    </div>
</div>
""", unsafe_allow_html=True)

# මීට පස්සේ එන්නේ කලින් තිබ්බ st.markdown("<h1>🚀... කොටස සහ අනිත් Code ටික
st.markdown("<h1>🚀 <span style='color: #e63946;'>Pro</span> CV Builder</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.2rem; color: #555;'>Enter details, select a stunning layout, and generate a <b>premium CV</b> effortlessly!</p>", unsafe_allow_html=True)

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

# 3. Tabs Layout
tab1, tab2, tab3 = st.tabs(["👤 Personal Info", "💼 Experience & Skills", "🎨 Design & Layout"])

with tab1:
    st.write("")
    st.markdown("<div class='section-header'>👤 Personal Details</div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        name     = st.text_input("✏️ Full Name", "John Doe")
        email    = st.text_input("📧 Email Address", "john.doe@email.com")
        location = st.text_input("📍 Location (City, Country)", "New York, USA")
    with col2:
        phone       = st.text_input("📞 Phone Number", "+1 234 567 890")
        linkedin    = st.text_input("🔗 LinkedIn Profile", "linkedin.com/in/johndoe")
        other_links = st.text_input("🌐 Portfolio / Other Links", "github.com/johndoe")

    st.write("")
    st.markdown("<div class='section-header'>📝 Professional Summary</div>", unsafe_allow_html=True)
    summary = st.text_area(
        "Write a compelling bio about yourself",
        "I am a highly motivated professional with a strong track record of delivering results. "
        "I excel in dynamic environments and am dedicated to continuous learning and growth.",
        height=220
    )

    st.write("")
    st.markdown("<div class='section-header'>📸 Profile Photo</div>", unsafe_allow_html=True)
    up_col1, up_col2 = st.columns([1, 2])
    with up_col1:
        uploaded_image = st.file_uploader(
            "Upload your headshot (JPG / PNG)",
            type=["jpg", "png", "jpeg"],
            help="Optional: A professional headshot makes your CV stand out!"
        )
    with up_col2:
        if uploaded_image is not None:
            st.image(uploaded_image, caption="✅ Your Photo Preview", width=160)
        else:
            st.markdown("""
            <div style="padding:20px; border-radius:12px; background:#fff0f0;
                        border:2px dashed #e63946; text-align:center; color:#aaa;">
                📷 No photo uploaded yet<br>
                <small>Optional — upload above to preview</small>
            </div>
            """, unsafe_allow_html=True)

with tab2:
    st.write("")
    st.markdown("<div class='section-header'>💼 Professional Background</div>", unsafe_allow_html=True)
    with st.expander("🏢 Work Experience", expanded=True):
        experience = st.text_area(
            "List your previous roles and responsibilities",
            "Senior Manager at BlackCorp (2020 - Present)\n- Led major projects increasing revenue by 20%.\n- Managed cross-functional teams.\n\nProject Coordinator at RedTech (2016 - 2020)\n- Streamlined operational workflows.",
            height=200
        )
    with st.expander("🎓 Education", expanded=True):
        education = st.text_area(
            "Your educational qualifications",
            "MBA - Redford University (2018 - 2020)\nBSc in Business Admin - State Uni (2014 - 2018)",
            height=130
        )
    with st.expander("⚡ Skills", expanded=True):
        skills = st.text_area(
            "Technical and soft skills (comma separated)",
            "Project Management, Leadership, Data Analysis, Strategic Planning, Public Speaking",
            height=120
        )

with tab3:
    st.write("")
    st.markdown("<div class='section-header'>🏛️ Choose Your CV Template</div>", unsafe_allow_html=True)

    # Session state init
    if "template_choice" not in st.session_state:
        st.session_state.template_choice = "Modern"

    # 🎨 CSS for preview cards (no f-string — clean, no conflicts)
    st.markdown("""
    <style>
        .cv-mock {
            width: 140px; height: 195px; background: white;
            border: 2.5px solid #e2e8f0; border-radius: 12px;
            overflow: hidden; position: relative;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            box-shadow: 0 6px 16px rgba(0,0,0,0.08);
        }
        .cv-mock:hover {
            transform: translateY(-12px) scale(1.05);
            box-shadow: 0 18px 36px rgba(230, 57, 70, 0.2);
            border-color: #ff8fa3;
        }
        .cv-mock.active-cv {
            border: 3.5px solid #e63946 !important;
            transform: scale(1.08) translateY(-6px) !important;
            animation: pulseGlow 1.8s ease-in-out infinite;
        }
        @keyframes pulseGlow {
            0%   { box-shadow: 0 0 12px rgba(230,57,70,0.4); }
            50%  { box-shadow: 0 0 28px rgba(230,57,70,0.85); }
            100% { box-shadow: 0 0 12px rgba(230,57,70,0.4); }
        }
        .mock-line  { background: #e2e8f0; height: 5px; border-radius: 3px; margin: 6px 10px; }
        .mock-title { background: #cbd5e1; width: 50%; height: 5px; margin-top: 10px; }
        .mock-pic   { width: 28px; height: 28px; border-radius: 50%; background: #cbd5e1; position: absolute; }
        .mock-name  { height: 9px; width: 60%; background: #94a3b8; margin: 10px; border-radius: 4px; }
        /* Modern */
        .m-mod .hdr { background: #004aad; height: 45px; width: 100%; position: relative; }
        .m-mod .mock-pic { top: 9px; left: 9px; background: rgba(255,255,255,0.9); }
        .m-mod .m-name { position: absolute; top: 16px; left: 44px; width: 55px; background: white; height: 7px; border-radius:4px; }
        /* Classic */
        .m-cla .mock-pic { top: 10px; right: 10px; border-radius: 4px; }
        /* Minimalist */
        .m-min .mock-name { background: #e63946; width: 75%; height: 11px; margin-bottom: 16px; }
        .m-min .mock-title { width: 32%; background: #e63946; }
        /* Professional */
        .m-pro .mock-name { margin: 12px auto; background: #333; }
        .m-pro .mock-title { background: #f1f5f9; width: 100%; height: 11px; margin: 9px 0; border-left: 3px solid #004aad; }
        /* 🌟 Left Bar */
        .m-leftbar { display: flex; overflow: hidden; }
        .m-leftbar .left-col { width: 38%; background: #2c3e50; height: 195px; padding: 10px 0; display: flex; flex-direction: column; align-items: center; }
        .m-leftbar .right-col { width: 62%; padding: 6px 0; }
        .m-leftbar .lb-pic { width: 30px; height: 30px; border-radius: 50%; background: #bdc3c7; margin-bottom: 6px; }
        .m-leftbar .lb-line { background: #53667a; height: 4px; width: 75%; margin: 3px auto; border-radius: 2px; }
        .m-leftbar .lb-title { background: #7f8c8d; width: 60%; height: 5px; margin: 8px auto 4px; border-radius: 2px; }
        .mock-label { text-align: center; margin-top: 10px; font-weight: 800; font-size: 0.95rem; }
    </style>
    """, unsafe_allow_html=True)

    # Each template's inner HTML content
    card_classes = {
        "Modern": "m-mod", "Classic": "m-cla", "Minimalist": "m-min",
        "Professional": "m-pro", "Left Bar": "m-leftbar"
    }
    card_inner = {
        "Modern": (
            '<div class="hdr"><div class="mock-pic"></div><div class="m-name mock-line"></div></div>'
            '<div class="mock-line mock-title"></div><div class="mock-line"></div>'
            '<div class="mock-line" style="width:75%;margin-left:10px;"></div>'
            '<div class="mock-line mock-title"></div><div class="mock-line"></div>'
            '<div class="mock-line" style="width:60%;margin-left:10px;"></div>'
        ),
        "Classic": (
            '<div class="mock-pic"></div><div class="mock-name"></div>'
            '<div class="mock-line" style="width:42%;margin-left:10px;"></div>'
            '<div class="mock-line mock-title"></div>'
            '<div class="mock-line"></div><div class="mock-line"></div>'
            '<div class="mock-line mock-title"></div><div class="mock-line"></div>'
        ),
        "Minimalist": (
            '<div class="mock-name"></div><div class="mock-line mock-title"></div>'
            '<div class="mock-line" style="width:90%;margin-left:10px;"></div>'
            '<div class="mock-line" style="width:72%;margin-left:10px;"></div>'
            '<div class="mock-line mock-title"></div>'
            '<div class="mock-line" style="width:85%;margin-left:10px;"></div>'
        ),
        "Professional": (
            '<div class="mock-name"></div>'
            '<div class="mock-line" style="width:42%;margin:0 auto 8px;"></div>'
            '<div class="mock-title"></div><div class="mock-line"></div>'
            '<div class="mock-line" style="width:78%;margin-left:10px;"></div>'
            '<div class="mock-title"></div><div class="mock-line"></div>'
        ),
        "Left Bar": (
            '<div class="left-col">'
            '<div class="lb-pic"></div>'
            '<div class="lb-line"></div><div class="lb-line" style="width:55%;"></div>'
            '<div class="lb-title"></div>'
            '<div class="lb-line"></div><div class="lb-line" style="width:50%;"></div>'
            '<div class="lb-title"></div>'
            '<div class="lb-line"></div>'
            '</div>'
            '<div class="right-col">'
            '<div class="mock-name" style="margin:12px 6px 6px;"></div>'
            '<div class="mock-line mock-title" style="margin-left:6px;"></div>'
            '<div class="mock-line" style="width:85%;margin-left:6px;"></div>'
            '<div class="mock-line mock-title" style="margin-left:6px;"></div>'
            '<div class="mock-line" style="width:80%;margin-left:6px;"></div>'
            '<div class="mock-line" style="width:65%;margin-left:6px;"></div>'
            '</div>'
        ),
    }

    # ✅ Render 5 cards in columns - with transparent selection overlay
    templates = ["Modern", "Classic", "Minimalist", "Professional", "Left Bar"]
    
    # 🌟 Invisible Button CSS hack to make cards clickable
    st.markdown("""
    <style>
        /* Make columns relative for button positioning */
        [data-testid="stVerticalBlock"] [data-testid="stColumn"] {
            position: relative;
        }
        
        /* Style the selection button to be transparent and cover the card */
        [data-testid="stColumn"] .stButton {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 195px; /* Matches .cv-mock height */
            z-index: 20;
        }
        
        [data-testid="stColumn"] .stButton button {
            width: 100% !important;
            height: 195px !important;
            background: transparent !important;
            border: none !important;
            color: transparent !important;
            box-shadow: none !important;
            cursor: pointer;
        }
        
        /* Update hover effect to work when hovering the column (since button is on top) */
        [data-testid="stColumn"]:hover .cv-mock {
            transform: translateY(-12px) scale(1.06) !important;
            box-shadow: 0 18px 36px rgba(230, 57, 70, 0.22) !important;
            border-color: #ff8fa3 !important;
        }
    </style>
    """, unsafe_allow_html=True)

    cols = st.columns(5)
    for i, tpl in enumerate(templates):
        with cols[i]:
            is_active    = st.session_state.template_choice == tpl
            active_class = "active-cv" if is_active else ""
            label_color  = "#e63946"   if is_active else "#888"
            
            # 1. Overlay Button (Hidden but clickable)
            if st.button("", key=f"select_{tpl}", use_container_width=True):
                st.session_state.template_choice = tpl
                st.rerun()
                
            # 2. Visual Card
            st.markdown(
                f'<div class="cv-mock {card_classes[tpl]} {active_class}">'
                + card_inner[tpl]
                + f'</div>'
                + f'<div class="mock-label" style="color:{label_color};">{tpl}</div>',
                unsafe_allow_html=True
            )

    template_choice = st.session_state.template_choice
    st.info(f"🎨 Selected Template: **{template_choice}**")

    st.divider()

    col_d1, = st.columns(1)
    with col_d1:
        st.markdown("### 🎨 2. Theme & Font")
        theme_color = st.color_picker("Choose Theme Color", "#e63946")

        # 3 font options
        font_choice = st.selectbox("Select Font Style", ["helvetica", "times", "courier"])

        # Map FPDF font names → CSS font-family
        font_css_map = {
            "helvetica": "Arial, Helvetica, sans-serif",
            "times":     "'Times New Roman', Times, serif",
            "courier":   "'Courier New', Courier, monospace"
        }
        preview_font_css = font_css_map[font_choice]

        # 🌟 Live Font Preview Box
        st.markdown(f"""
        <div style="margin-top:-10px; margin-bottom:15px; padding:12px; border-radius:8px;
                    background-color:#f8fafc; border:1px solid #cbd5e1;
                    box-shadow: inset 0 2px 4px rgba(0,0,0,0.02);">
            <span style="font-size:0.8rem; color:#64748b; text-transform:uppercase;
                         font-weight:700; letter-spacing:0.05em;">Font Preview:</span><br>
            <span style="font-family:{preview_font_css}; font-size:1.35rem;
                         color:{theme_color}; font-weight:700;">John Doe</span><br>
            <span style="font-family:{preview_font_css}; font-size:0.95rem;
                         color:#333;">Professional CV Layout</span>
        </div>
        """, unsafe_allow_html=True)



# 4. Universal FPDF Logic for 5 Templates
def generate_pdf(template, font, color_hex, img_path, name, email, phone, linkedin, summary, experience, education, skills):
    pdf = FPDF()
    pdf.add_page()
    r, g, b = hex_to_rgb(color_hex)
    
    # --- TEMPLATES LOGIC ---
    if template == "Modern":
        pdf.set_fill_color(r, g, b)
        pdf.rect(0, 0, 210, 45, "F")
        if img_path: pdf.image(img_path, x=10, y=5, w=35)
        pdf.set_font(font, "B", 26)
        pdf.set_text_color(255, 255, 255)
        pdf.set_xy(50, 12)
        pdf.cell(0, 10, name, new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_font(font, "", 12)
        contact_info = f"{email}  |  {phone}  |  {linkedin}"
        pdf.set_xy(50, 24)
        pdf.cell(0, 10, contact_info, new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.ln(20)

    elif template == "Classic":
        if img_path: pdf.image(img_path, x=160, y=10, w=35)
        pdf.set_font(font, "B", 26)
        pdf.set_text_color(r, g, b)
        pdf.cell(140, 15, name, new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_font(font, "", 12)
        pdf.set_text_color(80, 80, 80)
        contact_info = f"{email}  |  {phone}  |  {linkedin}"
        pdf.cell(140, 10, contact_info, new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.ln(15)

    elif template == "Minimalist":
        if img_path: pdf.image(img_path, x=10, y=10, w=30)
        pdf.set_xy(45, 15) if img_path else pdf.set_xy(10, 15)
        pdf.set_font(font, "B", 28)
        pdf.set_text_color(r, g, b)
        pdf.cell(0, 10, name.upper(), new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_x(45) if img_path else pdf.set_x(10)
        pdf.set_font(font, "", 11)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(0, 10, f"{email}  |  {phone}  |  {linkedin}", new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.ln(20)

    elif template == "Professional":
        pdf.set_font(font, "B", 24)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(0, 10, name, new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_font(font, "", 11)
        pdf.set_text_color(r, g, b)
        pdf.cell(0, 8, f"{email}  |  {phone}  |  {linkedin}", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_draw_color(r, g, b)
        pdf.set_line_width(1)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(10)
        if img_path: pdf.image(img_path, x=165, y=10, w=30)

    elif template == "Left Bar":
        # 1. Dark left sidebar (70mm wide, full A4 height)
        pdf.set_fill_color(44, 62, 80)
        pdf.rect(0, 0, 70, 297, "F")

        # --- LEFT COLUMN ---
        pdf.set_text_color(255, 255, 255)
        if img_path:
            pdf.image(img_path, x=15, y=12, w=40)
            left_y = 60
        else:
            left_y = 15

        # Contact section in sidebar
        pdf.set_xy(5, left_y)
        pdf.set_font(font, "B", 11)
        pdf.cell(60, 8, "CONTACT", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_draw_color(127, 140, 141)
        pdf.line(8, pdf.get_y(), 62, pdf.get_y())
        pdf.ln(3)
        pdf.set_font(font, "", 8)
        if email:    pdf.set_x(5); pdf.multi_cell(60, 5, email, align="C")
        if phone:    pdf.set_x(5); pdf.multi_cell(60, 5, phone, align="C")
        if linkedin: pdf.set_x(5); pdf.multi_cell(60, 5, linkedin, align="C")

        # Skills in sidebar
        if skills:
            pdf.ln(5)
            pdf.set_x(5)
            pdf.set_font(font, "B", 11)
            pdf.cell(60, 8, "SKILLS", new_x="LMARGIN", new_y="NEXT", align="C")
            pdf.line(8, pdf.get_y(), 62, pdf.get_y())
            pdf.ln(3)
            pdf.set_font(font, "", 8)
            for sk in skills.split(','):
                pdf.set_x(8)
                pdf.cell(55, 5, f"- {sk.strip()}", new_x="LMARGIN", new_y="NEXT")

        # --- RIGHT COLUMN ---
        pdf.set_left_margin(78)
        pdf.set_text_color(44, 62, 80)
        pdf.set_y(15)
        pdf.set_font(font, "B", 26)
        pdf.cell(0, 12, name.upper(), new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_font(font, "", 11)
        pdf.set_text_color(120, 120, 120)
        pdf.cell(0, 7, f"{email}  |  {phone}", new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.ln(8)

    # --- SECTIONS LOGIC ---
    def add_section(title, content):
        pdf.set_font(font, "B", 14)
        if template == "Professional":
            pdf.set_fill_color(240, 240, 240)
            pdf.set_text_color(r, g, b)
            pdf.cell(0, 10, f"  {title.upper()}", new_x="LMARGIN", new_y="NEXT", fill=True)
            pdf.ln(2)
        elif template == "Left Bar":
            pdf.set_text_color(44, 62, 80)
            pdf.cell(0, 10, title.upper(), new_x="LMARGIN", new_y="NEXT")
            pdf.set_draw_color(44, 62, 80)
            pdf.set_line_width(0.5)
            pdf.line(78, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(3)
        else:
            pdf.set_text_color(r, g, b)
            pdf.cell(0, 10, title.upper() if template == "Minimalist" else title, new_x="LMARGIN", new_y="NEXT")
            pdf.set_draw_color(r, g, b)
            pdf.set_line_width(0.5)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(3)
        pdf.set_font(font, "", 11)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, 6, content)
        pdf.ln(6)

    if summary: add_section("Profile", summary)
    if experience: add_section("Work Experience", experience)
    if education: add_section("Education", education)
    if skills and template != "Left Bar": add_section("Skills", skills)
    
    return bytes(pdf.output())

# 5. Generate Button Logic
with tab3:
    st.markdown("---")
    st.write("") 
    if st.button("🚀 Generate My CV Now"):
        if name.strip() != "":
            img_path = None
            if uploaded_image is not None:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                    tmp_file.write(uploaded_image.read())
                    img_path = tmp_file.name

            pdf_bytes = generate_pdf(template_choice, font_choice, theme_color, img_path, name, email, phone, linkedin, summary, experience, education, skills)
            # (location & other_links stored for future PDF header expansion)
            
            if img_path:
                os.remove(img_path)
                
            st.balloons()
            st.success(f"🎉 Awesome! Your '{template_choice}' CV has been successfully generated.")
            
            st.download_button(
                label="⬇️ Download CV as PDF",
                data=pdf_bytes,
                file_name=f"{name.replace(' ', '_')}_CV.pdf",
                mime="application/pdf"
            )
        else:
            st.error("⚠️ Please enter your Full Name before generating the CV!")