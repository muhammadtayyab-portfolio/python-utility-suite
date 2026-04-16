import shutil
import datetime
from pathlib import Path

def create_backup(source, destination):
    source_path = Path(source)
    dest_path   = Path(destination)

    
    if not source_path.exists():
        raise ValueError("Source folder not found...")
    if not source_path.is_dir():
        raise ValueError("its not a folder...")

    
    now = datetime.datetime.now()
    backup_name = f"backup_{now.strftime('%Y-%m-%d_%H-%M-%S')}"
    backup_path = dest_path / backup_name

    shutil.copytree(source_path, backup_path)

    total_files = len(list(backup_path.rglob("*")))

   
    log_file = backup_path / "backup.log"
    with open(log_file, "w",encoding="utf-8") as f:
        f.write(f"Date/Time  : {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Source     : {source}\n")
        f.write(f"Destination: {destination}\n")
        f.write(f"Total Files: {total_files}\n")
        f.write(f"Status     : Success ✅\n")
    
    data = []

    data.append({
        "No": 1,
        "Field": "Date/Time",
        "Value": now.strftime('%Y-%m-%d %H:%M:%S')
    })

    data.append({
        "No": 2,
        "Field": "Source",
        "Value": source
    })

    data.append({
        "No": 3,
        "Field": "Destination",
        "Value": destination
    })

    data.append({
        "No": 4,
        "Field": "Total Files",
        "Value": total_files
    })

    data.append({
        "No": 5,
        "Field": "Status",
        "Value": "Success 💯"
    })
    data.append({
        "No": 6,
        "Field": "Log file",
        "Value": "Created at destination ✅"
    })
    return data