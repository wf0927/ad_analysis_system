import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

class DataAnalyzer:
    def __init__(self):
        self.scaler = StandardScaler()
        self.kmeans = KMeans(n_clusters=3, n_init="auto", random_state=42)

    def eda_explore(self, df):
        """聚类之前：原始特征+派生指标探索，输出pairplot散点矩阵图"""
        feature_cols = ["cost", "click", "conversion", "bid", "cvr", "cpa"]
        df_sub = df[feature_cols].copy()
        g = sns.pairplot(df_sub)
        g.fig.suptitle("原始+派生指标散点矩阵(聚类前EDA)", y=1.02)
        g.savefig("data/eda_pairplot.png")
        plt.close()
        print("图1【聚类前EDA散点矩阵】已保存至 data/eda_pairplot.png")

    def cluster_ad(self, df):
        df = df.copy()

        # ========= 派生业务指标：转化率、单转化成本，处理除零异常 =========
        # cvr 转化率：conversion / click；click=0时填np.nan，填充为0
        df["cvr"] = np.where(df["click"] > 0, df["conversion"] / df["click"], 0)
        # cpa 单个转化成本 cost/conversion；conversion=0的记录给一个极大值，表示成本极高
        df["cpa"] = np.where(df["conversion"] > 0, df["cost"] / df["conversion"], 99999)

        # 现在参与聚类的特征：同时包含规模指标 + 效率指标
        feature_cols = ["cost", "click", "conversion", "bid", "cvr", "cpa"]

        # 聚类前EDA绘图（现在图也会带上转化率、转化成本）
        self.eda_explore(df)

        X = df[feature_cols].values
        X_scaled = self.scaler.fit_transform(X)
        labels = self.kmeans.fit_predict(X_scaled)

        df["cluster"] = labels

        # =========核心改动：按【平均单转化成本cpa升序】打标签=========
        # cpa越小，性价比越高，潜力越高
        cluster_summary = df.groupby("cluster")[feature_cols].mean()
        # 按cpa从小到大排序
        cluster_order = cluster_summary.sort_values("cpa", ascending=True).index

        map_label = {
            cluster_order[0]: "高潜力",   # cpa最低，获客成本最低，性价比最优
            cluster_order[1]: "中等",
            cluster_order[2]: "低效"      # cpa最高，获客贵，性价比差
        }
        df["level"] = df["cluster"].map(map_label)

        print("\n=====各聚类簇业务统计（按单转化成本CPA评估性价比）=====")
        print(cluster_summary.round(2))
        print("====================================================\n")

        return df