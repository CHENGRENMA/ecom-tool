import streamlit as st
from inventory import show_inventory
from competitor import show_competitor
from mock_data import generate_competitor_data

st.set_page_config(
    page_title="跨境电商运营工具",
    page_icon="📦",
    layout="wide"
)

st.markdown("""
<style>
    /* 整体背景 */
    .stApp { background-color: #F7F9FC; }
    
    /* 侧边栏 */
    [data-testid="stSidebar"] {
        background-color: #1A3A5C;
    }
    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }
    
    /* 顶部标题栏 */
    .top-banner {
        background-color: #1A3A5C;
        padding: 1.2rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    .top-banner h1 {
        color: #FFFFFF;
        font-size: 1.4rem;
        font-weight: 600;
        margin: 0;
    }
    .top-banner p {
        color: #A8C4E0;
        font-size: 0.85rem;
        margin: 0;
    }

    /* 数据卡片 */
    [data-testid="metric-container"] {
        background-color: #FFFFFF;
        border: 1px solid #E8EEF4;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    }

    /* 按钮 */
    .stButton > button {
        background-color: #1A3A5C;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
    }
    .stButton > button:hover {
        background-color: #2E75B6;
        color: white;
    }

    /* 输入框 */
    .stNumberInput input, .stTextInput input, .stTextArea textarea {
        border-radius: 8px;
        border: 1px solid #D0DCE8;
        background-color: #FFFFFF;
    }

    /* 隐藏默认菜单 */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

generate_competitor_data()

st.markdown("""
<div class="top-banner">
    <div>
        <h1>跨境电商运营工具</h1>
        <p>库存计划 · 竞品监控 · 数据可视化</p>
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("## 功能菜单")
page = st.sidebar.radio("", ["📊 竞品监控", "📦 库存计划"])

if page == "📊 竞品监控":
    show_competitor()
elif page == "📦 库存计划":
    show_inventory()