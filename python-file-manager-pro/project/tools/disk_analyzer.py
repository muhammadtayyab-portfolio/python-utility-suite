from pathlib import Path

def analyze_disk(folder):

    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder doesn't exist...")
    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")

    files_data = []
    total_size = 0

    for file in folder_path.rglob("*"):

        if file.is_file():

            size_kb = file.stat().st_size / 1024
            total_size += size_kb

            files_data.append({
                "name": file.name,
                "size": size_kb,
                "path": str(file.resolve())
            })

    # sort largest first
    files_data.sort(key=lambda x: x["size"], reverse=True)

    top_10 = files_data[:10]

    data = []

    for i, file in enumerate(top_10, 1):

        percentage = round(file["size"] * 100 / total_size, 2)

        data.append({
            "No": i,
            "File Name": file["name"],
            "Size (KB)": round(file["size"], 2),
            "Percentage": f"{percentage}%",
            "Path": file["path"]
        })

    # summary row
    data.append({
        "No": "",
        "File Name": "Total Size",
        "Size (KB)": round(total_size, 2),
        "Percentage": "",
        "Path": ""
    })

    return data