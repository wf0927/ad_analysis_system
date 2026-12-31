import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

class DataAnalyzer:
    def __init__(self):
        self.scaler = StandardScaler()
        self.kmeans = KMeans(n_clusters=3, n_init="auto", random_state=42)

    def cluster_ad(self, df):
        feature_cols = ["cost", "click", "conversion", "bid"]
        X = df[feature_cols].values
        X_scaled = self.scaler.fit_transform(X)
        labels = self.kmeans.fit_predict(X_scaled)

        df = df.copy()
        df["cluster"] = labels

        # 按簇均值排序，映射标签：高潜力、中等、低效
        cluster_summary = df.groupby("cluster")[feature_cols].mean()
        cluster_order = cluster_summary.sort_values("conversion", ascending=False).index
        map_label = {
            cluster_order[0]: "高潜力",
            cluster_order[1]: "中等",
            cluster_order[2]: "低效"
        }
        df["level"] = df["cluster"].map(map_label)
        return df