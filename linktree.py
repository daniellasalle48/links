import streamlit as st

st.set_page_config(page_title="Links", layout="centered")

# ---------- CSS ----------
st.markdown(
    """
    <style>
        .stApp {
            background-color: #fdecef;
        }

        .block-container {
            max-width: 520px;
            padding-top: 70px;
        }

        .card {
            background: #ffffff;
            padding: 42px 48px;
            border-radius: 16px;
            box-shadow: 0 6px 16px rgba(0,0,0,0.04); /* softer shadow */
            text-align: center;
            margin-bottom: 28px;
        }

        .name {
            font-family: Georgia, serif;
            font-size: 34px;          /* smaller */
            font-weight: 500;         /* less heavy */
            color: #222222;
            margin-bottom: 6px;
        }

        .subtitle {
            font-family: Arial, sans-serif;
            font-size: 11px;
            letter-spacing: 2.5px;
            text-transform: uppercase;
            color: #8a7a7a;
        }

        /* Streamlit link buttons */
        div[data-testid="stLinkButton"] a {
            width: 100%;
            justify-content: center;
            background: transparent;
            border: 1px solid #ecd6da;
            color: #2a2a2a;
            border-radius: 12px;
            padding: 13px 16px;
            font-size: 15px;
            transition: background-color 0.15s ease;
        }

        div[data-testid="stLinkButton"] a:hover {
            background-color: #fbe6ea;
        }

        .stLinkButton {
            margin: 0.5rem 0;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Header ----------
st.markdown(
    """
    <div class="card">
        <div class="name">Daniella Salle</div>
        <div class="subtitle">LINKS</div>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- Links ----------
st.link_button("VSCO", "https://vsco.co/daniella-salle")
st.link_button("Writing", "https://daniellasalle.substack.com")
st.link_button("Poshmark", "https://poshmark.com/closet/daniellas149")
