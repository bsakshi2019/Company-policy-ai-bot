import streamlit as st

st.set_page_config(
    page_title="Company Policy AI Bot",
    page_icon="🏢",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: #f7f7f9;
    }

    .main-title {
        color: #7a1533;
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .subtitle {
        color: #666666;
        text-align: center;
        font-size: 18px;
        margin-bottom: 38px;
    }

    div[data-testid="stButton"] > button {
        width: 100%;
        min-height: 180px;
        border-radius: 18px;
        border: 2px solid #ead7dc;
        background: white;
        color: #7a1533;
        padding: 28px;
        font-size: 22px;
        font-weight: 700;
        white-space: normal;
    }

    div[data-testid="stButton"] > button:hover {
        border-color: #7a1533;
        background: #fff8fa;
        color: #7a1533;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="main-title">Company Policy AI Bot</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="subtitle">Select the portal you want to access</div>',
    unsafe_allow_html=True,
)

hr_col, employee_col = st.columns(2, gap="large")

with hr_col:
    if st.button(
        "HR Admin Portal\n\nUpload and Manage Company Policies",
        use_container_width=True,
    ):
        st.session_state.selected_portal = "HR Admin Portal"

with employee_col:
    if st.button(
        "Employee Policy Assistant\n\nAsk Questions About Company Policies",
        use_container_width=True,
    ):
        st.session_state.selected_portal = "Employee Policy Assistant"

selected_portal = st.session_state.get("selected_portal")

if selected_portal == "HR Admin Portal":
    st.info("HR portal selected. Login will be added in Phase 3.")
elif selected_portal == "Employee Policy Assistant":
    st.info("Employee portal selected. The chatbot will be added in a later phase.")