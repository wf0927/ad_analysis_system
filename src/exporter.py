import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

# Mac中文全局配置
plt.rcParams["font.family"] = ["PingFang SC"]
plt.rcParams["font.sans-serif"] = ["PingFang SC"]
plt.rcParams["axes.unicode_minus"] = False
cn_font = FontProperties(family="PingFang SC")

class ResultExporter:
    def __init__(self):
        # 配色：高潜力绿色，中等蓝色，低效红色
        self.color_map = {
            "高潜力": "#2ecc71",
            "中等": "#3498db",
            "低效": "#e74c3c"
        }

    def export_csv(self, df, out_path="data/ad_result.csv"):
        df.to_csv(out_path, index=False, encoding="utf‑8‑sig")
        print(f"结果csv已输出：{out_path}")

    def print_summary(self, df):
        print("\n========聚类结果汇总统计========")
        summary = df.groupby("level")[["cost", "click", "conversion", "bid", "cvr", "cpa"]].mean().round(2)
        print(summary)
        print("================================\n")

    def plot_cost_conversion(self, df):
        """图1：消耗 VS 转化量（规模视角，旧图）"""
        plt.figure(figsize=(8, 6))
        for level, color in self.color_map.items():
            sub = df[df["level"] == level]
            plt.scatter(sub["cost"], sub["conversion"], c=color, label=level, alpha=0.6)

        plt.title("广告聚类：消耗‑转化分布（规模视角）", fontproperties=cn_font)
        plt.xlabel("消耗 cost", fontproperties=cn_font)
        plt.ylabel("转化量 conversion", fontproperties=cn_font)
        plt.legend(prop=cn_font)
        plt.tight_layout()
        plt.savefig("data/chart_output.png")
        plt.close()
        print("图1【消耗‑转化】已保存 data/chart_output.png")

    def plot_cost_cpa(self, df):
        """图2：消耗 VS CPA单转化成本（性价比视角，新增）"""
        plt.figure(figsize=(8, 6))
        for level, color in self.color_map.items():
            sub = df[df["level"] == level]
            plt.scatter(sub["cost"], sub["cpa"], c=color, label=level, alpha=0.6)

        plt.title("广告聚类：消耗‑单转化成本CPA（性价比视角）", fontproperties=cn_font)
        plt.xlabel("消耗 cost", fontproperties=cn_font)
        plt.ylabel("单转化成本 CPA（数值越高越贵）", fontproperties=cn_font)
        plt.legend(prop=cn_font)
        plt.tight_layout()
        plt.savefig("data/chart_cost_cpa.png")
        plt.close()
        print("图2【消耗‑CPA性价比】已保存 data/chart_cost_cpa.png")

    def export_all(self, df):
        self.export_csv(df)
        self.print_summary(df)
        self.plot_cost_conversion(df)
        self.plot_cost_cpa(df)