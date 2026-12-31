import pandas as pd
import matplotlib.pyplot as plt

class ResultExporter:
    def __init__(self):
        plt.rcParams["font.sans-serif"] = ["Arial"]

    def save_csv(self, df, out_path="data/ad_result.csv"):
        df.to_csv(out_path, index=False, encoding="utf-8")
        print(f"结果文件已保存：{out_path}")

    def print_summary(self, df):
        print("\n===== 广告计划聚类汇总 =====")
        print(df["level"].value_counts())

    def plot_chart(self, df):
        plt.figure(figsize=(8,5))
        color_map = {"高潜力":"#2E8B57", "中等":"#4682B4", "低效":"#CD5C5C"}
        for level, color in color_map.items():
            sub = df[df["level"] == level]
            plt.scatter(sub["cost"], sub["conversion"], c=color, label=level, alpha=0.7)
        plt.xlabel("消耗")
        plt.ylabel("转化")
        plt.title("广告消耗 vs 转化 聚类分布")
        plt.legend()
        plt.tight_layout()
        plt.savefig("data/chart_output.png")
        plt.close()
        print("散点图已保存至 data/chart_output.png")