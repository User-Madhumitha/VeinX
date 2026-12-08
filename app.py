import streamlit as st

from veinx.ui import THEME_OPTIONS, inject_styles, render_sidebar_brand
from veinx.views import (
    render_about,
    render_daily_routine,
    render_history,
    render_home,
    render_screening,
    render_wearable,
)


st.set_page_config(
    page_title="VeinX | Vascular care, made clearer",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

PAGES = {
    "Overview": render_home,
    "AI vein screening": render_screening,
    "Daily routine": render_daily_routine,
    "Compression band": render_wearable,
    "Patient history": render_history,
    "About VeinX": render_about,
}

if "page" not in st.session_state:
    st.session_state.page = "Overview"

with st.sidebar:
    render_sidebar_brand()
    st.selectbox(
        "Design template",
        options=THEME_OPTIONS,
        key="ui_theme",
        help="Switch between VeinX's signature, clinical-light, and midnight visual styles.",
    )
    st.markdown('<div class="sidebar-label">WORKSPACE</div>', unsafe_allow_html=True)
    selected_page = st.radio(
        "Main navigation",
        list(PAGES),
        label_visibility="collapsed",
        key="page",
    )
    st.markdown(
        """
        <div class="sidebar-note">
          <span class="status-dot"></span>
          <span>Prototype environment<br><b>Demo data only</b></span>
        </div>
        """,
        unsafe_allow_html=True,
    )

inject_styles(st.session_state.ui_theme)
PAGES[selected_page]()
