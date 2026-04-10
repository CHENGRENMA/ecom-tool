import streamlit as st
from inventory import show_inventory
from competitor import show_competitor
from mock_data import generate_competitor_data

st.set_page_config(page_title="跨境电商运营工具", layout="wide")

generate_competitor_data()

st.title("跨境电商运营工具")

st.sidebar.title("功能菜单")
page = st.sidebar.radio("选择模块", ["竞品监控", "库存计划"])

if page == "竞品监控":
    show_competitor()

elif page == "库存计划":
    show_inventory()