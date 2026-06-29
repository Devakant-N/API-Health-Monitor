# ==========================================
# API Health Monitor
# Main Program
# ==========================================

import csv

from config import APIS, TIMEOUT, REPORT_FILE
from api_checker import check_api


def save_report(results):
    """
    Save API results to a CSV file.
    """

    with open(REPORT_FILE, mode="w", newline="") as file:

        writer = csv.writer(file)

        # Write CSV Header
        writer.writerow([
            "API",
            "Status",
            "HTTP Code",
            "Response Time (sec)",
            "JSON"
        ])

        # Write API Results
        for result in results:

            writer.writerow([
                result["API"],
                result["Status"],
                result["HTTP Code"],
                result["Response Time"],
                result["JSON"]
            ])


def display_report(results):
    """
    Display report on terminal.
    """

    print("\n")
    print("=" * 65)
    print("           API HEALTH MONITOR REPORT")
    print("=" * 65)

    for result in results:

        print(f"\nAPI           : {result['API']}")
        print(f"Status        : {result['Status']}")
        print(f"HTTP Code     : {result['HTTP Code']}")
        print(f"Response Time : {result['Response Time']} sec")
        print(f"JSON          : {result['JSON']}")

        print("-" * 65)


def main():

    print("=" * 65)
    print("         API HEALTH MONITOR STARTED")
    print("=" * 65)

    results = []

    # Check every API
    for api_name, api_url in APIS.items():

        result = check_api(api_name, api_url, TIMEOUT)

        results.append(result)

    # Display report
    display_report(results)

    # Save report
    save_report(results)

    print("\nCSV Report Generated Successfully!")
    print(f"Saved as : {REPORT_FILE}")

    print("\nMonitoring Completed Successfully.")


# Entry Point

if __name__ == "__main__":

    main()