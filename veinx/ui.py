"""Shared visual elements and styles for the VeinX prototype."""

import streamlit as st


THEME_OPTIONS = ("VeinX Signature", "Clinical Minimal", "Midnight Focus")

THEME_OVERRIDES = {
    "Clinical Minimal": """
        <style>
        :root {
          --navy:#17364b; --teal:#168b80; --cyan:#54b8bf; --ink:#244154;
          --muted:#718895; --line:#e2eceb; --surface:#fff; --canvas:#f4f9f8;
        }
        [data-testid="stHeader"] { background:rgba(244,249,248,.94); }
        [data-testid="stSidebar"] { background:linear-gradient(180deg,#fff 0%,#f4faf9 100%); }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] .stRadio label,
        [data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] { color:#244154 !important; }
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background:#e3f4f1; }
        .brand-name,.sidebar-note b { color:#244154; }
        .brand-caption,.sidebar-label { color:#82969d; }
        .sidebar-note { color:#718895; background:#fff; border-color:#e2eceb; }
        .hero { background:linear-gradient(112deg,#17364b 0%,#1d5b68 65%,#168b80 140%); }
        .card,.info-card,div[data-testid="stMetric"] { box-shadow:0 5px 20px rgba(36,65,84,.045); }
        .metric-label,.metric-foot,.section-caption,.info-copy { color:#718895; }
        .metric-icon { background:#e8f6f2; }
        .notice { background:#fff8ec; color:#775f39; border-left-color:#e5b35d; }
        .notice strong { color:#624b27; }
        .result-card { background:#eaf7f3; border-color:#cce8df; }
        .result-title { color:#1b4c4a; }
        .result-copy { color:#577a78; }
        </style>
    """,
    "Midnight Focus": """
        <style>
        :root {
          color-scheme:dark;
          --navy:#edf5fb; --teal:#52d0c0; --cyan:#66cde0; --ink:#d9e7f0;
          --muted:#9aafbf; --line:#2b4355; --surface:#14293a; --canvas:#0b1926;
        }
        .stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"] { background:#0b1926; color:#d9e7f0; }
        [data-testid="stHeader"] { background:rgba(11,25,38,.94); }
        [data-testid="stSidebar"] { background:linear-gradient(180deg,#071521 0%,#0d2130 100%); }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] .stRadio label,
        [data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] { color:#d9e7f0 !important; }
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background:rgba(82,208,192,.15); }
        .brand-name,.sidebar-note b { color:#d9e7f0; }
        .brand-caption,.sidebar-label { color:#8ba3b4; }
        .sidebar-note { color:#a8bdca; background:rgba(255,255,255,.035); border-color:rgba(255,255,255,.1); }
        h1,h2,h3,.section-heading,.info-title,.metric-value { color:#edf5fb !important; }
        .stApp [data-testid="stWidgetLabel"] p,
        .stApp [data-testid="stCaptionContainer"] p { color:#9aafbf; }
        .hero { background:linear-gradient(112deg,#10283b 0%,#164454 65%,#147c77 140%); }
        .hero-eyebrow { color:#8ce7d7; }
        .hero-copy { color:#c2d5df; }
        .hero-chip { background:rgba(255,255,255,.09); color:#e7f8f4; }
        .card,.info-card,div[data-testid="stMetric"] {
          background:#14293a; border-color:#2b4355; box-shadow:0 8px 26px rgba(0,0,0,.18);
        }
        .metric-label,.metric-foot,.section-caption,.info-copy { color:#9aafbf; }
        .metric-icon { background:#1b3c49; }
        .notice { background:#382f21; color:#e8d5ad; border-left-color:#d1a353; }
        .notice strong { color:#f3e5c4; }
        .result-card { background:#16353a; border-color:#28565a; }
        .result-title { color:#d8f1eb; }
        .result-copy { color:#aecdc8; }
        .soft-divider { background:#2b4355; }
        .stButton > button { color:#edf5fb; background:#14293a; border-color:#2b4355; }
        .stButton > button[kind="primary"] { color:#071521; background:linear-gradient(110deg,#52d0c0,#66cde0); }
        [data-baseweb="select"] > div,
        [data-testid="stSelectbox"] [role="group"] {
          color:#d9e7f0 !important; background:#14293a !important; border-color:#2b4355 !important;
        }
        [data-testid="stSelectbox"] input { color:#d9e7f0 !important; -webkit-text-fill-color:#d9e7f0; }
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stDateInput"] input,
        [data-testid="stTextArea"] textarea { color:#d9e7f0; background:#14293a; border-color:#2b4355; }
        [data-testid="stSidebar"] input[type="radio"] { accent-color:#52d0c0; }
        [data-testid="stTabs"] button { color:#9aafbf; }
        [data-testid="stTabs"] button[aria-selected="true"] { color:#52d0c0; }
        </style>
    """,
}


def inject_styles(theme="VeinX Signature"):
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

        :root {
          --navy: #10243a;
          --navy-soft: #1b3853;
          --teal: #0e9b91;
          --cyan: #45c5d5;
          --ink: #172d42;
          --muted: #718397;
          --line: #e5edf2;
          --surface: #ffffff;
          --canvas: #f4f8fa;
        }
        html, body, [class*="css"] {
          font-family: 'DM Sans', sans-serif;
        }
        .stApp { background: var(--canvas); color: var(--ink); }
        [data-testid="stHeader"] { background: rgba(244,248,250,.92); }
        [data-testid="stSidebar"] {
          background: linear-gradient(180deg, #10243a 0%, #142e48 100%);
          border-right: 0;
        }
        [data-testid="stSidebar"] > div:first-child { padding-top: 1.4rem; }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #d3e2ec; }
        [data-testid="stSidebar"] .stRadio label {
          color: #d5e1e9 !important;
          padding: .38rem .5rem;
        }
        [data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] {
          color: #d5e1e9;
        }
        [data-testid="stSidebar"] [data-testid="stRadio"] > div { gap: .22rem; }
        [data-testid="stSidebar"] [role="radiogroup"] label {
          border-radius: 10px;
          padding: .4rem .55rem;
        }
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
          background: rgba(69,197,213,.16);
          color: #fff !important;
        }
        .stApp [data-testid="stWidgetLabel"] p,
        .stApp [data-testid="stCaptionContainer"] p { color:var(--muted); }
        h1, h2, h3 { font-family: 'Manrope', sans-serif !important; color: var(--navy); }
        h1 { font-size: 2rem !important; letter-spacing: -.04em; }
        h2 { font-size: 1.35rem !important; letter-spacing: -.025em; }
        h3 { font-size: 1.02rem !important; letter-spacing: -.01em; }
        .block-container { max-width: 1440px; padding-top: 2.2rem; padding-bottom: 3rem; }
        .brand-lockup { display:flex; align-items:center; gap:11px; margin:0 0 2.2rem 4px; }
        .brand-mark {
          width:39px; height:39px; border-radius:13px;
          display:grid; place-items:center; color:#fff; font:800 21px 'Manrope';
          background:linear-gradient(145deg,#43c6d6,#0e9b91);
          box-shadow:0 7px 20px rgba(14,155,145,.24);
        }
        .brand-name { font:800 20px 'Manrope'; letter-spacing:-.04em; color:white; }
        .brand-caption { color:#91a9bb; font-size:10px; letter-spacing:.12em; text-transform:uppercase; }
        .sidebar-label { color:#7791a5; font-size:10px; font-weight:700; letter-spacing:.16em; margin:0 0 10px 8px; }
        .sidebar-note {
          display:flex; gap:10px; align-items:center; margin:2rem 4px 0;
          padding:12px; border:1px solid rgba(255,255,255,.1); border-radius:12px;
          color:#a9bdcb; font-size:11px; line-height:1.55;
          background:rgba(255,255,255,.035);
        }
        .sidebar-note b { color:#e4f1f5; font-weight:600; }
        .status-dot { width:8px; height:8px; border-radius:50%; background:#4bd2b0; box-shadow:0 0 0 4px rgba(75,210,176,.12); flex:none; }
        .page-kicker { color:var(--teal); font-weight:700; letter-spacing:.13em; font-size:10px; text-transform:uppercase; margin-bottom:7px; }
        .page-subtitle { color:var(--muted); font-size:14px; margin-top:-9px; margin-bottom:24px; }
        .hero {
          position:relative; overflow:hidden; padding:30px 32px; border-radius:20px;
          color:#fff; background:linear-gradient(112deg,#10243a 0%,#1b4960 65%,#168f91 140%);
          box-shadow:0 12px 30px rgba(16,36,58,.12); margin:4px 0 22px;
        }
        .hero:after {
          content:""; position:absolute; width:270px; height:270px; right:-45px; top:-130px;
          border:1px solid rgba(255,255,255,.12); border-radius:50%;
          box-shadow:0 0 0 30px rgba(255,255,255,.035),0 0 0 70px rgba(255,255,255,.025);
        }
        .hero-eyebrow { color:#8ee4df; font-size:11px; font-weight:700; letter-spacing:.13em; text-transform:uppercase; }
        .hero-title { color:#fff; font:700 28px 'Manrope'; letter-spacing:-.04em; margin:9px 0 8px; }
        .hero-copy { max-width:600px; color:#c1d5df; font-size:13px; line-height:1.65; }
        .hero-chip { display:inline-block; margin-top:17px; padding:7px 11px; border-radius:99px; background:rgba(255,255,255,.1); color:#e8f7f5; font-size:10px; }
        .card {
          height:100%; background:var(--surface); border:1px solid var(--line); border-radius:16px;
          padding:19px 20px; box-shadow:0 4px 18px rgba(28,57,79,.035);
        }
        .metric-label { color:#788b9d; font-size:11px; font-weight:600; }
        .metric-value { color:var(--navy); font:800 25px 'Manrope'; margin:8px 0 3px; letter-spacing:-.04em; }
        .metric-foot { color:#8b9aaa; font-size:10px; }
        .metric-icon { float:right; width:34px; height:34px; display:grid; place-items:center; border-radius:11px; background:#e9f8f6; color:var(--teal); font-size:16px; }
        .section-heading { color:var(--navy); font:700 15px 'Manrope'; margin:0 0 4px; }
        .section-caption { color:#8494a3; font-size:11px; margin:0 0 14px; }
        .info-card { background:#fff; border:1px solid var(--line); border-radius:16px; padding:20px; height:100%; }
        .info-icon { font-size:20px; margin-bottom:13px; }
        .info-title { color:var(--navy); font:700 14px 'Manrope'; margin-bottom:6px; }
        .info-copy { color:#728497; font-size:12px; line-height:1.65; }
        .notice {
          border-left:3px solid #e8ad55; background:#fff8eb; color:#775c2d;
          border-radius:8px; padding:12px 14px; font-size:11px; line-height:1.6;
        }
        .notice strong { color:#644817; }
        .result-card { background:#effaf8; border:1px solid #cfeee8; border-radius:15px; padding:19px; }
        .result-tag { color:#118879; font-size:10px; font-weight:800; letter-spacing:.1em; text-transform:uppercase; }
        .result-title { color:#173d49; font:700 18px 'Manrope'; margin:8px 0 5px; }
        .result-copy { color:#597780; font-size:12px; line-height:1.6; }
        .soft-divider { height:1px; background:var(--line); margin:15px 0; }
        div[data-testid="stMetric"] {
          background:#fff; border:1px solid var(--line); border-radius:15px;
          padding:15px 17px; box-shadow:0 4px 18px rgba(28,57,79,.035);
        }
        div[data-testid="stMetricLabel"] { color:#788b9d; }
        div[data-testid="stMetricValue"] { color:var(--navy); font-family:'Manrope'; }
        .stButton > button {
          border-radius:10px; font-weight:700; border:1px solid #dce7ec;
          color:var(--navy); background:white; transition:all .15s ease;
        }
        .stButton > button[kind="primary"] {
          color:#fff; border:0; background:linear-gradient(110deg,#0e9b91,#28b7b2);
          box-shadow:0 5px 13px rgba(14,155,145,.18);
        }
        .stButton > button:hover { border-color:#48bdb4; color:var(--teal); }
        .stButton > button[kind="primary"]:hover { color:#fff; filter:brightness(1.04); }
        [data-testid="stFileUploader"] { border-radius:13px; }
        [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:12px; overflow:hidden; }
        @media (max-width: 760px) {
          .block-container { padding:1.4rem 1rem 2rem; }
          .hero { padding:23px 20px; }
          .hero-title { font-size:23px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if theme in THEME_OVERRIDES:
        st.markdown(THEME_OVERRIDES[theme], unsafe_allow_html=True)


def render_sidebar_brand():
    st.markdown(
        """
        <div class="brand-lockup">
          <div class="brand-mark">V</div>
          <div><div class="brand-name">VeinX</div><div class="brand-caption">vascular insights</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_heading(kicker, title, subtitle):
    st.markdown(
        f'<div class="page-kicker">{kicker}</div><h1>{title}</h1>'
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True,
    )


def metric_card(label, value, detail, icon):
    st.markdown(
        f"""
        <div class="card">
          <div class="metric-icon">{icon}</div>
          <div class="metric-label">{label}</div>
          <div class="metric-value">{value}</div>
          <div class="metric-foot">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
