from pathlib import Path


class ReportWriter:
    def save(self, df, output_type: str, filename: str) -> None:
        output_type = output_type.lower()
        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        report_df = df.copy().round(4).fillna("-")

        report_df = report_df.rename(columns={
            "column_name": "Column",
            "column_type": "Type",
            "row_count": "Rows",
            "missing_count": "Missing",
            "missing_percent": "Missing %",
            "distinct_values": "Distinct values",
            "min": "Min",
            "max": "Max",
            "mean": "Mean",
            "median": "Median",
            "mode": "Mode",
            "zero_percent": "Zero %",
            "variance": "Variance",
            "std_dev": "Std",
            "iqr": "IQR",
            "coef_variation": "CV",
        })

        if output_type == "markdown":
            path.write_text(report_df.to_markdown(index=False), encoding="utf-8")

        elif output_type == "html":
            html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>DataFrame Summary Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 24px;
            background-color: #ffffff;
            color: #222;
        }}

        h1 {{
            margin: 0 0 8px 0;
            font-size: 28px;
        }}

        p {{
            margin: 0 0 18px 0;
            color: #555;
            font-size: 14px;
        }}

        table {{
            border-collapse: collapse;
            width: 100%;
            font-size: 13px;
        }}

        th, td {{
            border: 1px solid #d0d0d0;
            padding: 8px 10px;
            text-align: left;
            vertical-align: middle;
        }}

        th {{
            background-color: #f3f3f3;
            font-weight: bold;
        }}

        tr:nth-child(even) {{
            background-color: #fafafa;
        }}
    </style>
</head>
<body>
    <h1>DataFrame Summary Report</h1>
    <p>Summary statistics for the input dataframe.</p>
    {report_df.to_html(index=False)}
</body>
</html>
"""
            path.write_text(html, encoding="utf-8")

        elif output_type == "xlsx":
            report_df.to_excel(path, index=False)

        else:
            raise ValueError("Unsupported output type. Use markdown, html or xlsx.")