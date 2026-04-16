import csv
from pathlib import Path



def clean_csv(file_path, output_name,dst_path):
    file = Path(file_path)

    
    if not file.exists():
        raise ValueError("File not found!")
    if file.suffix != ".csv":
        raise ValueError("It's not a CSV file!")

    all_rows = []
    with open(file, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            all_rows.append(row)

    total_rows = len(all_rows)

    
    non_empty_rows  = []
    for row in all_rows:
        if any(row):
            non_empty_rows.append(row)

    empty_removed   = total_rows - len(non_empty_rows)

    
    seen = set()
    cleaned_rows = []
    for row in non_empty_rows:
        row_tuple   = tuple(row)
        if row_tuple not in seen:
            seen.add(row_tuple)
            cleaned_rows.append(row)
    duplicates_removed = len(non_empty_rows) - len(cleaned_rows)

    
    output_path = Path(dst_path) / f"{output_name}.csv"
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(cleaned_rows)



    report_lst = []

    report_lst.append({
        "No": 1,
        "Description": "Total Rows (Original)",
        "Count": total_rows
    })

    report_lst.append({
        "No": 2,
        "Description": "Empty Rows Removed",
        "Count": empty_removed
    })

    report_lst.append({
        "No": 3,
        "Description": "Duplicates Removed",
        "Count": duplicates_removed
    })

    report_lst.append({
        "No": 4,
        "Description": "Final Clean Rows",
        "Count": len(cleaned_rows)
    })

    return report_lst
