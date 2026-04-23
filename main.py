import argparse

from sklearn.datasets import load_iris

from app import DataSummarizer, ReportWriter


def load_iris_dataframe():
    iris = load_iris(as_frame=True)
    df = iris.frame.copy()
    df["species"] = df["target"].map(dict(enumerate(iris.target_names)))
    df = df.drop(columns=["target"])
    return df


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-type", choices=["markdown", "html", "xlsx"], default="html")
    parser.add_argument("--out", default="iris_report.html")
    args = parser.parse_args()

    df = load_iris_dataframe()

    summarizer = DataSummarizer(df)
    summary = summarizer.summarize()

    writer = ReportWriter()
    writer.save(summary, args.output_type, args.out)

    print(f"Report saved successfully: {args.out}")


if __name__ == "__main__":
    main()