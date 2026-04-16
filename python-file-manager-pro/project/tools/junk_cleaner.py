from pathlib import Path
from send2trash import send2trash
import shelve


JUNK_EXTENSIONS = (".tmp", ".log", ".cache", ".bak", ".old", ".temp", ".dmp", ".chk")


def scan_junk(folder):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("folder doesn't exists...")
    if not folder_path.is_dir():
        raise ValueError("it's not a folder...")
    
    junk_data = []
    for file in folder_path.rglob(f"*.*"):
        if file.suffix in JUNK_EXTENSIONS:
            junk_data.append(str(file.resolve()))
    
    if len(junk_data) == 0:
        print("Junk files not found...")
    
    return junk_data



def show_report(junk_files):

    data = []

    for i, path in enumerate(junk_files, 1):

        file = Path(path)
        size_kb = round(file.stat().st_size / 1024, 2)

        data.append({
            "No": i,
            "File Name": file.name,
            "Size (KB)": f"{size_kb} KB",
            "Full Path": str(path)
        })

    # summary row
    data.append({
        "No": "",
        "File Name": "Total Junk Files",
        "Size (KB)": len(junk_files),
        "Full Path": ""
    })

    return data





def delete_junk(junk_files):

    db_path = Path(__file__).parent.parent / "db"
    db_path.mkdir(parents=True, exist_ok=True)

    report = []
    count = 1

    with shelve.open(str(db_path / "junk_record")) as db:

        ls = db.get("deleted", [])

        for path in junk_files:

            file = Path(path)

            if file.exists():

                data = {
                    "name": file.name,
                    "path": str(file)
                }

                ls.append(data)

                send2trash(str(file))

                report.append({
                    "No": count,
                    "File": file.name,
                    "Status": "Deleted 🗑️"
                })

            else:

                report.append({
                    "No": count,
                    "File": file.name,
                    "Status": "Not Found ⚠️"
                })

            count += 1

        db["deleted"] = ls

    return report
