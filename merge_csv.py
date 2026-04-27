import csv
import os
import glob

# Create output directory
os.makedirs("test_cases_csv", exist_ok=True)

# Get all CSV files
csv_files = sorted(glob.glob("test_cases_csv/*.csv"))

# Output file
output_file = "test_cases_csv/All_Test_Cases.csv"

# Write merged CSV
with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    writer = None
    
    for csv_file in csv_files:
        with open(csv_file, 'r', encoding='utf-8') as infile:
            reader = csv.reader(infile)
            header = next(reader)  # Skip header from each file
            
            if writer is None:
                writer = csv.writer(outfile)
                writer.writerow(header)  # Write header once
            
            for row in reader:
                writer.writerow(row)

print(f"Merged {len(csv_files)} CSV files into: {output_file}")

# Count total rows
with open(output_file, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    total_rows = sum(1 for _ in reader)
    print(f"Total rows (steps): {total_rows}")