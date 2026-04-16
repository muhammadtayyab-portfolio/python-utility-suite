import zipfile
import datetime
from pathlib import Path
from send2trash import send2trash


def create_zip_backup(source, destination):
    source_path = Path(source)
    dest_path   = Path(destination)

    
    if not source_path.exists():
        raise ValueError("Source folder not found!")
    if not source_path.is_dir():
        raise ValueError("It's not a folder!")

    dest_path.mkdir(parents=True, exist_ok=True)

    
    now = datetime.datetime.now()
    zip_name = f"backup_{now.strftime('%Y-%m-%d_%H-%M-%S')}.zip"
    zip_path = dest_path / zip_name

    
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in source_path.rglob("*"):
            if file.is_file():
                zf.write(file, file.relative_to(source_path))

    print(f"✅ Backup created: {zip_name}")


    return str(zip_path)


def show_zip_contents(zip_path):
    data = []
    with zipfile.ZipFile(zip_path, "r") as zf:
        for i, info in enumerate(zf.infolist(), 1):
            size_kb = round(info.file_size / 1024, 2)
            data.append({"ID" : i,"File Name": info.filename,"Size (KB)": f"{size_kb} KB"})

    print("\n📦 ZIP CONTENTS:")
    return data


def cleanup_old_backups(dest_path):
    dest = Path(dest_path)

    
    backups = sorted(dest.glob("backup_*.zip"))

    if len(backups) <= 5:
        return

    
    old_backups = backups[:-5]  

    for old in old_backups:
        send2trash(str(old))
        print(f"🗑️  Old backup removed: {old.name}")

    print(f"✅ Cleanup done! {len(old_backups)} old backup(s) removed!")