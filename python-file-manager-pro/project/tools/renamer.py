from pathlib import Path
import shelve

db_path = Path(__file__).parent.parent / "db"

def rename_files(folder, prefix, extention="*"):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder doesn't exist...")

    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")

   
    db_path.mkdir(parents=True, exist_ok=True)

    counters = {}
    data = []
    count = 1

    with shelve.open(str(db_path / "records")) as db:

        ext_clean = extention.replace(".", "")

        for files in folder_path.glob(f"*.{ext_clean}"):

            ext = files.suffix

            if ext not in counters:
                counters[ext] = 1

            new_name = f"{prefix}_{counters[ext]:03d}{ext}"
            new_path = files.resolve().parent / new_name

            old_path = str(files.resolve())

            files.rename(new_path)

            counters[ext] += 1

            ls = db.get("renamed", [])
            ls.append({"old": old_path, "new": str(new_path)})
            db["renamed"] = ls

            data.append({
                "No": count,
                "Old Name": Path(old_path).name,
                "New Name": new_name,
                "Path": str(new_path)
            })

            count += 1

    return data




def undo_rename():

    data = []
    count = 1

    with shelve.open(str(db_path / "records")) as db:

        for record in db["renamed"]:

            new = Path(record["new"])

            if new.exists():

                new.rename(record["old"])

                data.append({
                    "No": count,
                    "Restored Name": Path(record["old"]).name,
                    "Path": record["old"],
                    "Status": "Restored ✅"
                })

                count += 1

    return data