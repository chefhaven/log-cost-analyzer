import sys
import json
import csv
from tabulate import tabulate
from parsers import parse_log, parse_billing
from report import count_levels, totals_by_team, busiest_minute

def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)
    log_path, billing_path = sys.argv[1], sys.argv[2]
    try:
        entries, malformed = parse_log(log_path)
    except FileNotFoundError:
        print(f"Error: {log_path} not found.")
        sys.exit(1)
    try:
        billing = parse_billing(billing_path)
    except FileNotFoundError:
        print(f"Error: {billing_path} not found.")
        sys.exit(1)
    log_counts = count_levels(entries)
    print("Log counts by service (ERROR / WARNING)")
    print(tabulate([[s, v["ERROR"], v["WARNING"]] for s, v in sorted(log_counts.items())], headers=["Service", "ERROR", "WARNING"], tablefmt="github"))
    print(f"\nMalformed log lines skipped: {malformed}")
    totals = totals_by_team(billing)
    print("\nBilling by team")
    print(tabulate([[t, f"{v['total_cost']:.2f}", f"{v['total_budget']:.2f}", "Yes" if v["over_budget"] else "No"] for t, v in sorted(totals.items())], headers=["Team", "Total cost", "Total budget", "Over budget?"], tablefmt="github"))
    minute, count = busiest_minute(entries)
    print(f"\nBusiest minute: {minute} ({count} entries)")
    report_data = {"log_by_service": log_counts, "billing_by_team": totals, "malformed_lines": malformed, "busiest_minute": {"minute": minute, "count": count}}
    with open("report.json", "w") as f:
        json.dump(report_data, f, indent=2)
    with open("report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["type", "name", "metric", "value"])
        for s, v in log_counts.items():
            writer.writerow(["log", s, "ERROR", v["ERROR"]])
            writer.writerow(["log", s, "WARNING", v["WARNING"]])
        for t, v in totals.items():
            writer.writerow(["billing", t, "total_cost", f"{v['total_cost']:.2f}"])
            writer.writerow(["billing", t, "total_budget", f"{v['total_budget']:.2f}"])
            writer.writerow(["billing", t, "over_budget", v["over_budget"]])
    print("\nSaved report.json and report.csv")

if __name__ == "__main__":
    main()
