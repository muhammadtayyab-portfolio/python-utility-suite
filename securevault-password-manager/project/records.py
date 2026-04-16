import csv
from pathlib import Path

FILE_PATH = Path(__file__).parent.parent
folder = FILE_PATH / "records"
file_path = folder / "data.csv"

def records(web, email, password):
    
    folder.mkdir(parents=True, exist_ok=True)

    
    file_exists = file_path.exists()

    with open(file_path, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="|")

        if not file_exists:
            writer.writerow(["Website", "Email", "Password"])

        writer.writerow([web, email, password])

def read_all():
    data = []
    with open(file_path,"r",newline="",encoding="utf-8")as f:
        reader = csv.reader(f,delimiter="|")
        next(reader)
        for row in reader:
            data.append(row)

    if len(data) == 0:
        raise ValueError("Records not found")
    return data

def search(key):
    data = []
    with open(file_path,"r",newline="",encoding="utf-8")as f:
        reader = csv.reader(f,delimiter="|")
        next(reader)
        for row in reader:
            if key in row:
                data.append(row)

    if len(data) == 0:
        raise ValueError("Records not found")
    return data


