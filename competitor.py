import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os
from datetime import datetime

SAVE_FILE = "competitor_data.csv"

def load_data():
    if os.path.exists(SAVE_FILE):
        return pd.read_csv(SAVE_FILE, encoding='utf-8-sig')
    else:
        return pd.DataFrame(columns=[
            "记录时间", "竞品名称", "价格", "评分", "评论数", "Listing标题"
        ])

def save_data(df):
    df.to_csv(SAVE_FILE, index=False, encoding='utf-8-sig')

def show_competitor():
    st.markdown("""
    <style>
        .competitor-card {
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
        .price-up { color: #E74C3C; font-weight: 600; }
        .price-down { color: #27AE60; font-weight: 600; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<p class="section-title">📊 录入竞品数据</p>', unsafe_allow_html=True)
    

    df = load_data()

    # 录入区域
  

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("竞品名称")
        price = st.number_input("价格", min_value=0.0, value=0.0)
        rating = st.number_input("评分", min_value=0.0, max_value=5.0, value=0.0)

    with col2:
        reviews = st.number_input("评论数", min_value=0, value=0)
        listing = st.text_area("Listing标题")

    if st.button("保存记录"):
        if name == "":
            st.warning("请输入竞品名称")
        else:
            new_row = {
                "记录时间": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "竞品名称": name,
                "价格": price,
                "评分": rating,
                "评论数": reviews,
                "Listing标题": listing
            }
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            save_data(df)
            st.success(f"已保存：{name}")

    # 历史记录展示
   

    if df.empty:
        st.info("暂无记录，请先录入竞品数据")
    else:
        st.markdown('<p class="section-title">📋 历史记录</p>', unsafe_allow_html=True)

        st.dataframe(df, use_container_width=True)

        # 选择要对比的竞品
        st.subheader("价格走势对比")
        all_names = df["竞品名称"].unique().tolist()
        selected = st.multiselect("选择竞品", all_names, default=all_names)

        if selected:
            fig = go.Figure()
            for competitor_name in selected:
                data = df[df["竞品名称"] == competitor_name]
                fig.add_trace(go.Scatter(
                    x=data["记录时间"],
                    y=data["价格"],
                    mode="lines+markers",
                    name=competitor_name
                ))
            fig.update_layout(
                title="竞品价格走势",
                xaxis_title="时间",
                yaxis_title="价格",
            )
            st.plotly_chart(fig, use_container_width=True)

        # 竞品评分对比
        st.subheader("竞品评分对比")
        latest = df.sort_values("记录时间").groupby("竞品名称").last().reset_index()

        fig2 = go.Figure(data=[go.Bar(
            x=latest["竞品名称"],
            y=latest["评分"],
            text=latest["评分"],
            textposition="auto"
        )])
        fig2.update_layout(
            title="最新评分对比",
            yaxis_range=[0, 5]
        )
        st.plotly_chart(fig2, use_container_width=True)       

  
