import streamlit as st
import pandas as pd
import plotly.graph_objects as go

def show_inventory():
    st.markdown("""
    <style>
        .inventory-card {
            background-color: #FFFFFF;
            border: 1px solid #E8EEF4;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 1px 4px rgba(0,0,0,0.06);
        }
        .section-title {
            color: #1A3A5C;
            font-size: 1rem;
            font-weight: 600;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #E8EEF4;
        }
        .warning-card {
            background-color: #FFF8F0;
            border-left: 4px solid #E67E22;
            border-radius: 8px;
            padding: 1rem 1.5rem;
        }
        .danger-card {
            background-color: #FFF0F0;
            border-left: 4px solid #E74C3C;
            border-radius: 8px;
            padding: 1rem 1.5rem;
        }
        .success-card {
            background-color: #F0FFF4;
            border-left: 4px solid #27AE60;
            border-radius: 8px;
            padding: 1rem 1.5rem;
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<p class="section-title">📦 库存节点输入</p>', unsafe_allow_html=True)
   

    col1, col2 = st.columns(2)

    with col1:
        full = st.number_input("FULL库存", min_value=0, value=0)
        full_transit = st.number_input("FULL在途", min_value=0, value=0)
        overseas_stock = st.number_input("海外仓在库", min_value=0, value=0)

    with col2:
        overseas_transit = st.number_input("海外仓在途", min_value=0, value=0)
        domestic_arrival = st.number_input("国内到货", min_value=0, value=0)
        purchase_transit = st.number_input("采购在途", min_value=0, value=0)

    daily_sales = st.number_input("日均销量（件）", min_value=1, value=10)
    shipping_days = st.number_input("海运天数", min_value=1, value=60)

    # 计算总库存
    total_inventory = (full + full_transit + overseas_stock + 
                      overseas_transit + domestic_arrival + purchase_transit)

    # 计算库存天数
    inventory_days = total_inventory / daily_sales

    # 计算建议补货量
    suggested_order = max(0, (shipping_days * daily_sales) - total_inventory)

    # 显示计算结果
    st.subheader("库存分析结果")

    col3, col4, col5 = st.columns(3)

    with col3:
        st.metric("总库存", f"{total_inventory} 件")

    with col4:
        st.metric("库存天数", f"{inventory_days:.1f} 天")

    with col5:
        st.metric("建议补货量", f"{suggested_order:.0f} 件")

    # 预警判断
    if inventory_days < shipping_days:
        st.error(f"⚠️ 库存不足！当前库存仅够 {inventory_days:.1f} 天，低于海运周期 {shipping_days} 天，建议立即下单补货 {suggested_order:.0f} 件")
    elif inventory_days < shipping_days * 1.2:
        st.warning(f"📦 库存偏低，剩余 {inventory_days:.1f} 天，建议近期安排补货")
    else:
        st.success(f"✅ 库存健康，当前可用 {inventory_days:.1f} 天")

    
    # 库存结构图
    st.subheader("库存结构分布")

    labels = ["FULL库存", "FULL在途", "海外仓在库", "海外仓在途", "国内到货", "采购在途"]
    values = [full, full_transit, overseas_stock, overseas_transit, domestic_arrival, purchase_transit]

    # 过滤掉数值为0的节点
    filtered = [(l, v) for l, v in zip(labels, values) if v > 0]

    if filtered:
        labels_f, values_f = zip(*filtered)
        fig = go.Figure(data=[go.Pie(
            labels=labels_f,
            values=values_f,
            hole=0.4
        )])
        fig.update_layout(title="各节点库存占比")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("请输入库存数据以显示图表")