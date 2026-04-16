from pathlib import Path
import os
import shutil

CATEGORIES = {
    "Images"     : [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos"     : [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
    "Audio"      : [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", ".m4a"],
    "Documents"  : [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx", ".csv", ".odt"],
    "Archives"   : [".zip", ".rar", ".tar", ".gz", ".7z", ".bz2"],
    "Code"       : [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json"],
    "Executables": [".exe", ".msi", ".bat", ".sh", ".apk"],
    "Fonts"      : [".ttf", ".otf", ".woff", ".woff2"],
    "Others"     : []
}

def file_organizer(folder):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder doesn't exist...")

    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")


    for category in CATEGORIES.keys():
        os.makedirs(folder_path/category, exist_ok=True)

    data  = []
    count = 0

    for file in folder_path.glob("*"):
        if file.is_file():
            moved = False

            for category, extensions in CATEGORIES.items():
                if file.suffix.lower() in extensions:
                    shutil.move(str(file.resolve()), str(folder_path/category))
                    data.append({"id": count, "name": file.name, "folder": category})
                    count += 1
                    moved = True
                    break

            
            if not moved:
                shutil.move(str(file.resolve()), str(folder_path/"Others"))
                data.append({"id": count, "name": file.name, "folder": "Others"})
                count += 1

    return data