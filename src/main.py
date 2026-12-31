from reader import DataReader
from analyzer import DataAnalyzer
from exporter import ResultExporter

def main():
    reader = DataReader("data/ad_data.csv")
    records, df = reader.read_and_validate()
    analyzer = DataAnalyzer()
    result_df = analyzer.cluster_ad(df)
    exporter = ResultExporter()
    exporter.save_csv(result_df)
    exporter.print_summary(result_df)
    exporter.plot_chart(result_df)

if __name__ == "__main__":
    main()