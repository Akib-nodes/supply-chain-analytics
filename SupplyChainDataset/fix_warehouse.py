import csv
import re
import os

input_file = r'E:\CSV FILES\SupplyChainDataset\unified_supply_chain.csv'
output_file = r'E:\CSV FILES\SupplyChainDataset\unified_supply_chain_fixed.csv'

print(f"Reading from: {input_file}")
print(f"File size: {os.path.getsize(input_file) / (1024*1024):.1f} MB")

rows_processed = 0
warehouse_cleaned = 0

with open(input_file, 'r', newline='', encoding='utf-8') as fin, \
     open(output_file, 'w', newline='', encoding='utf-8') as fout:
    
    reader = csv.reader(fin)
    writer = csv.writer(fout)
    
    # Process header
    header = next(reader)
    # Rename warehouse_id (index 10) to warehouse_location
    old_header = header[10]
    header[10] = 'warehouse_location'
    print(f"Header: renamed '{old_header}' -> 'warehouse_location'")
    print(f"Full header: {header}")
    writer.writerow(header)
    
    # Process data rows
    for row in reader:
        # Clean warehouse name (index 9): strip _WH_XXX suffix
        warehouse_val = row[9]
        cleaned = re.sub(r'_WH_\d+$', '', warehouse_val)
        if cleaned != warehouse_val:
            warehouse_cleaned += 1
        row[9] = cleaned
        
        writer.writerow(row)
        rows_processed += 1
        
        if rows_processed % 100000 == 0:
            print(f"  Processed {rows_processed:,} rows...")

print(f"\nDone! Processed {rows_processed:,} data rows")
print(f"Warehouse names cleaned: {warehouse_cleaned:,}")

# Replace original with fixed version
print(f"\nReplacing original file...")
os.replace(output_file, input_file)
print(f"Original file replaced with fixed version.")
print(f"Final file size: {os.path.getsize(input_file) / (1024*1024):.1f} MB")
