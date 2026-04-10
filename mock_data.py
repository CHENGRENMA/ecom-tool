import pandas as pd
from datetime import datetime, timedelta
import os

def generate_competitor_data():
    if os.path.exists("competitor_data.csv"):
        return

    competitors = ["SoundBuds Pro X1", "AudioNova C2", "OpenAir Clip 1"]
    base_prices = [49.99, 39.99, 44.99]
    base_ratings = [4.5, 4.2, 4.7]
    base_reviews = [1200, 850, 2100]

    rows = []
    for i in range(8):
        date = datetime.now() - timedelta(weeks=i*2)
        for j, name in enumerate(competitors):
            rows.append({
                "记录时间": date.strftime("%Y-%m-%d %H:%M"),
                "竞品名称": name,
                "价格": round(base_prices[j] + (i * 0.5 * (-1 if j == 0 else 1)), 2),
                "评分": base_ratings[j],
                "评论数": base_reviews[j] + i * 50,
                "Listing标题": f"{name} Wireless Earbuds Bluetooth 5.0"
            })

    df = pd.DataFrame(rows)
    df.to_csv("competitor_data.csv", index=False, encoding='utf-8-sig')
    print("竞品模拟数据已生成")

def generate_inventory_data():
    return {
        "full": 500,
        "full_transit": 200,
        "overseas_stock": 300,
        "overseas_transit": 150,
        "domestic_arrival": 100,
        "purchase_transit": 250,
        "daily_sales": 30,
        "shipping_days": 60
    }