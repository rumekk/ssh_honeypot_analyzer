import re
import argparse
import csv
from collections import Counter


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Path to log file.")
    parser.add_argument("-n", type=int, default=5, help="Number of IPs to display.")
    parser.add_argument("--date", help="Date filter (e.g. YYYY-MM-DD).")
    parser.add_argument("--export", help="Insert filename.")

    args = parser.parse_args()

    ip_pattern = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"
    date_pattern = r"^\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2}:\d{2})?"
    ip_counter = Counter()
    
    first_date = None
    last_date = None

    with open(args.file) as file:
        for line in file:
            if args.date and not line.startswith(args.date):
                continue
            
            IPs_found = re.findall(ip_pattern, line)
        
            if IPs_found:
                ip_counter.update(IPs_found)
                
                date_match = re.search(date_pattern, line)
                if date_match:
                    timestamp = date_match.group(0)
                    if not first_date:
                        first_date = timestamp
                    last_date = timestamp

    to_display = ip_counter.most_common(args.n)

    if not to_display:
        if args.date:
            print("No data for provided date.")
        else:
            print("No IP address found in the provided file.")

    else:
        if first_date and last_date:
            print(f'Time range: {first_date} -- {last_date}.')
            print(f'Unique IPs: {len(ip_counter)}.')
            
        if args.date:
            print(f'Logs from date {args.date}:')

        for ip, count in to_display:
            print(f'IP address: {ip}, number of entries {count}.')
            
        if args.export:
            filename = args.export
            
            if not filename.endswith('.csv'):
                filename += ".csv"

            with open(filename, mode='w', newline='') as csv_file:
                writer = csv.writer(csv_file)
                
                writer.writerow(['IP_address', 'Count'])
                
                for ip, count in to_display:
                    writer.writerow([ip, count])
                
                print(f'Report saved to file {filename}.')
