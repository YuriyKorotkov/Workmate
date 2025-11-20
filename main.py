import argparse
import os
import csv
from reports.performance import PerformanceReport
from tabulate import tabulate

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='+', required=True, help='CSV files with data')
    parser.add_argument('--report', required=True, help='Report name')
    args = parser.parse_args()

    data = []
    for file in args.files:
        if not os.path.exists(file):
            print(f"File not found: {file}")
            continue
        with open(file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data.extend(list(reader))

    if args.report == 'performance':
        report = PerformanceReport(data)
        report_table = report.generate()
        print(tabulate(report_table, headers="keys", tablefmt="grid"))

if __name__ == "__main__":
    main()
