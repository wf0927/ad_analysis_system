import pandas as pd

class DataReader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.required_cols = ["date", "plan_name", "cost", "click", "conversion", "bid"]

    def read_and_validate(self):
        try:
            df = pd.read_csv(self.file_path)
        except FileNotFoundError:
            raise FileNotFoundError("数据文件不存在")

        missing = [c for c in self.required_cols if c not in df.columns]
        if missing:
            raise ValueError(f"缺少必要字段：{missing}")

        # 简单清洗空值
        df = df.dropna(subset=["cost", "click", "conversion", "bid"])
        records = df.to_dict("records")
        return records, df