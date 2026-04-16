from pathlib import Path




def search_by_extension(folder, ext):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder dosen't exists...")
    
    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")
    
    files_lst = []
    for files in folder_path.rglob(f"*.{ext}"):
        
        data = {
            "Name": files.name,
            "Size": int(files.stat().st_size)/1024,
            "Date": files.stat().st_ctime,
            "Path": str(files.resolve())
        }
        files_lst.append(data)
    if len(files_lst) == 0:
        raise ValueError("Given folder don't have any file...")
    
    return files_lst



def search_by_keyword(folder, keyword):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder dosen't exists...")
    
    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")
    
    files_lst = []
    for files in folder_path.rglob(f"*.*"):
        if files.suffix in [".txt",".csv",".log"]:
            try:
                with open(files.resolve(),"r", encoding="utf-8") as f:
                    for line in f:
                        if keyword in line:
                            data = {
                                "Name": files.name,
                                "Size": int(files.stat().st_size),
                                "Date": files.stat().st_ctime,
                                "Path": str(files.resolve())
                            }
                            files_lst.append(data) 
            except:
                raise("error")
    if len(files_lst) == 0:
        raise ValueError("Given folder don't have any file...")
    
    return files_lst



def search_by_name(folder, search_name):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder dosen't exists...")
    
    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")
    
    files_lst = []
    for files in folder_path.rglob(f"*.*"):
        if search_name.lower() in files.stem.lower():
            data = {
                "Name": files.name,
                "Size": int(files.stat().st_size)/1024,
                "Date": files.stat().st_ctime,
                "Path": str(files.resolve())
            }
            files_lst.append(data)
    if len(files_lst) == 0:
        raise ValueError("Given folder don't have any file...")
    
    return files_lst



def search_by_size(folder, min_kb, max_kb):
    folder_path = Path(folder)

    if not folder_path.exists():
        raise ValueError("Folder dosen't exists...")
    
    if not folder_path.is_dir():
        raise ValueError("It's not a folder...")
    
    files_lst = []
    for files in folder_path.rglob(f"*.*"):
        size = int(files.stat().st_size)/1024 
        if size >= int(min_kb) and size <= int(max_kb):
            data = {
                "Name": files.name,
                "Size": size,
                "Date": files.stat().st_ctime,
                "Path": str(files.resolve())
            }
            files_lst.append(data)
    if len(files_lst) == 0:
        raise ValueError("Given folder don't have any file...")
    
    return files_lst 