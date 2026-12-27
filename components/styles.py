import streamlit as st

def apply_styles():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    :root { --bg:#090b16; --panel:#111528; --muted:#9299b5; --purple:#9b7bff; --cyan:#55d6e8; }
    .stApp {background: radial-gradient(ellipse at 75% 0%, #24204b 0%, #0b0d1b 38%, #080a13 78%); color:#f4f3ff; font-family:'DM Sans',sans-serif;}
    [data-testid="stSidebar"] {background:linear-gradient(180deg,#111426,#0b0d19); border-right:1px solid #272943;}
    [data-testid="stSidebar"] * {color:#e9e8ff;}
    .brand {display:flex;gap:12px;align-items:center;padding:12px 4px 28px;font-family:'Space Grotesk';letter-spacing:2px;}
    .brand b {font-size:22px}.brand small {display:block;font-size:9px;color:#9994c8;letter-spacing:2px}
    .brand-icon {display:grid;place-items:center;width:42px;height:42px;border-radius:14px;background:linear-gradient(135deg,#a17cff,#4ccfe4);font-size:23px;color:#fff;box-shadow:0 5px 24px #8064ff55}
    .eyebrow,.section-label {color:#9d8cff;font-size:10px;font-weight:700;letter-spacing:2.5px;margin:16px 0}
    .hero-title,.page-title {font-family:'Space Grotesk',sans-serif;font-size:clamp(42px,6vw,66px);line-height:1.05;font-weight:700;letter-spacing:-2px;margin:0}
    .hero-title span,.page-title span {background:linear-gradient(90deg,#b69cff,#63d9e8);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
    .sub-title {color:#a6abc4;font-size:16px;max-width:620px;margin:18px 0 34px}
    .feature-card {background:linear-gradient(145deg,#171b32dd,#101426dd);border:1px solid #303454;border-radius:18px;padding:20px;min-height:135px;box-shadow:0 12px 35px #0002}
    .feature-card b {font-size:15px}.feature-card p {font-size:12px;color:#9da4c0;margin:7px 0 0}
    .feature-icon {width:35px;height:35px;display:grid;place-items:center;border-radius:11px;background:#7660db33;color:#b7a5ff;font-size:19px;margin-bottom:12px}
    .side-note,.info-panel {background:linear-gradient(135deg,#211d42,#121b30);border:1px solid #39345e;border-radius:16px;padding:17px;margin-top:18px}
    .side-note p,.info-panel p {color:#aeb3cc;font-size:13px}
    .online-dot {display:inline-block;width:7px;height:7px;background:#56e6ae;border-radius:50%;margin-right:6px}
    .task-row {background:#151a2d;border:1px solid #2a304c;border-radius:12px;padding:14px;margin:8px 0}
    .stChatMessage {background:#13182b;border:1px solid #282e49;border-radius:16px;padding:12px;margin:10px 0}
    .stChatInput textarea {background:#171b30!important;color:white!important}
    .stButton>button[kind="primary"],.stFormSubmitButton>button {background:linear-gradient(90deg,#8868ef,#4cbfd8);border:0;border-radius:12px;color:white;font-weight:700}
    .stButton>button {border-radius:10px;border:1px solid #343957}
    .stTextInput input {background:#14192b;color:white;border:1px solid #343957;border-radius:10px}
    [data-testid="stFileUploader"] {background:#14192b;border:1px dashed #6356a2;border-radius:16px;padding:16px}
    #MainMenu,footer {visibility:hidden}
    </style>
    """, unsafe_allow_html=True)
