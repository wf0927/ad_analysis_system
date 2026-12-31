from src.reader import DataReader
from src.analyzer import DataAnalyzer
import os

def main():
    csv_path = "data/ad_data.csv"
    if not os.path.exists(csv_path):
        print("数据文件不存在，请检查 data 目录下的 csv！")
        return

    reader = DataReader(csv_path)
    records, df = reader.read_and_validate()
    print(f"读取成功，一共 {len(records)} 条投放记录")

    analyzer = DataAnalyzer()
    result_df = analyzer.cluster_ad(df)

    print("\n==== 分析结果预览 ====")
    print(result_df[["plan_name","cost","click","conversion","cvr","cpa","level"]].head())

    # 输出分类汇总
    print("\n==== 各等级广告计划数量 ====")
    print(result_df["level"].value_counts())

if __name__ == "__main__":
    main()