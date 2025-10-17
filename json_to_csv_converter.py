import json
import csv
import argparse
from pathlib import Path

def json_to_csv(json_file_path, csv_file_path):
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        if not isinstance(data, list):
            raise ValueError("JSON must be a list of dictionaries.")

        # Get all unique keys
        keys = set()
        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Each item in the list must be a dictionary.")
            keys.update(item.keys())

        keys = sorted(keys)

        with open(csv_file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            for item in data:
                writer.writerow(item)

        print(f"✅ Successfully converted '{json_file_path}' to '{csv_file_path}'")

    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="Convert JSON (list of dicts) to CSV.")
    parser.add_argument("json_file", help="Input JSON file path")
    parser.add_argument("csv_file", help="Output CSV file path")
    args = parser.parse_args()

    json_path = Path(args.json_file)
    csv_path = Path(args.csv_file)

    if not json_path.exists():
        print(f"❌ Input file '{json_path}' does not exist.")
        return

    json_to_csv(json_path, csv_path)

if __name__ == "__main__":
    main()
