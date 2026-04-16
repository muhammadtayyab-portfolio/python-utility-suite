from pathlib import Path
import csv


def csv_merger(folder, output_name,destination):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("folder not found...")
    if not folder_path.is_dir():
        raise ValueError("its not a folder...")
    
    csv_files = []
    for file in folder_path.rglob("*.csv"):
        csv_files.append(str(file.resolve()))


    seen = set()
    all_rows = []
    total_rows_read = 0

    for i, file in enumerate(csv_files):
        with open(file,"r",newline="",encoding="utf-8")as f:
            reader = csv.reader(f)

            if i == 0 :
                header = next(reader)
            else:
                next(reader)

            for row in reader:
                total_rows_read += 1
                row_tuple = tuple(row)
                if row_tuple not in seen:
                    seen.add(row_tuple)
                    all_rows.append(row)
            
    output = Path(destination) / "result"
    output.mkdir(parents=True, exist_ok=True)
    with open(output/f"{output_name}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for i in all_rows:
            writer.writerow(i)
        

        

    data = []

   
    for i, file in enumerate(csv_files, 1):
        with open(file, "r", encoding="utf-8") as f:
            row_count = sum(1 for _ in f) - 1

        data.append({
            "No": i,
            "File Name": Path(file).name,
            "Rows": row_count
        })


   
    data.append({
        "No": "",
        "File Name": "Total Files Merged",
        "Rows": len(csv_files)
    })

    data.append({
        "No": "",
        "File Name": "Total Rows",
        "Rows": len(all_rows)
    })

    data.append({
        "No": "",
        "File Name": "Duplicates Removed",
        "Rows": total_rows_read - len(all_rows)
    })

    data.append({
        "No": "",
        "File Name": "Output File",
        "Rows": str(output / f"{output_name}.csv")
    })

    return data
