import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

class DataAnalyzer:
    def __init__(self):
        self.scaler = StandardScaler()
        self.kmeans = KMeans(n_clusters=3, n_init="auto", random_state=42)

    def cluster_ad(self, df):
        df = df.copy()
        # 衍生指标
        df["cvr"] = np.where(df["click"] > 0, df["conversion"] / df["click"], np.nan)
        df["cpa"] = np.where(df["conversion"] > 0, df["cost"] / df["conversion"], 99999)

        feature_cols = ["cost", "click", "conversion", "bid", "cvr", "cpa"]
        X = df[feature_cols].values
        X_scaled = self.scaler.fit_transform(X)
        labels = self.kmeans.fit_predict(X_scaled)
        df["cluster"] = labels

        cluster_summary = df.groupby("cluster")[feature_cols].mean()
        cluster_order = cluster_summary.sort_values("cpa", ascending=True).index
        map_label = {
            cluster_order[0]: "高潜力",
            cluster_order[1]: "中等",
            cluster_order[2]: "低效"
        }
        df["level"] = df["cluster"].map(map_label)
        return df