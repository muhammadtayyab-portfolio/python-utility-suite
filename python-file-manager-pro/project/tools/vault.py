import shelve
import shutil
from pathlib import Path


vault_path = Path(__file__).parent.parent / ".vault"
db_path    = str(Path(__file__).parent.parent / "db" / "vault_db")


def setup_vault(password):

    vault_path.mkdir(parents=True, exist_ok=True)

    with shelve.open(db_path) as db:

        if "password" in db:
            return [
                {"No":1,"Field":"Status","Value":"Vault already exists ❌"}
            ]

        db["password"] = password
        db["files"] = {}

    return [
        {"No":1,"Field":"Vault","Value":"Created Successfully ✅"},
        {"No":2,"Field":"Location","Value":str(vault_path)}
    ]



def lock_file(file_path, password):

    ok, msg = verify_password(password)
    if not ok:
        return [{"No":1,"Field":"Status","Value":msg + " ❌"}]

    file = Path(file_path)

    if not file.exists():
        return [{"No":1,"Field":"Status","Value":"File not found ❌"}]

    dest = vault_path / file.name

    shutil.move(str(file), str(dest))

    with shelve.open(db_path) as db:

        files = db.get("files", {})

        files[file.name] = str(file.resolve())

        db["files"] = files

    data = [
        {"No":1,"Field":"File","Value":file.name},
        {"No":2,"Field":"Status","Value":"Locked in Vault 🔒"}
    ]

    return data   
    



def unlock_file(file_name, password):

    ok, msg = verify_password(password)
    if not ok:
        return [{"No":1,"Field":"Status","Value":msg + " ❌"}]

    with shelve.open(db_path) as db:

        files = db.get("files", {})

        if file_name not in files:
            return [{"No":1,"Field":"Status","Value":"File not in vault ❌"}]

        original_path = files[file_name]

        vault_file = vault_path / file_name

        shutil.move(str(vault_file), original_path)

        del files[file_name]

        db["files"] = files

    return [
        {"No":1,"Field":"File","Value":file_name},
        {"No":2,"Field":"Status","Value":"Restored Successfully 🔓"}
    ]



def change_password(old_password,new_password):

    ok, msg = verify_password(old_password)
    if not ok:
        return [{"No":1,"Field":"Status","Value":msg + " ❌"}]

    with shelve.open(db_path) as db:

        db["password"] = new_password

    return [
        {"No":1,"Field":"Status","Value":"Password Changed ✅"}
    ]


def list_vault(password):

    ok, msg = verify_password(password)
    if not ok:
        return [{"No":1,"File Name":msg + " ❌","Original Path":""}]

    with shelve.open(db_path) as db:

        files = db.get("files", {})

        if not files:
            return [{"No":"","File Name":"Vault Empty","Original Path":""}]

        data = []

        for i,(name,path) in enumerate(files.items(),1):

            data.append({
                "No": i,
                "File Name": name,
                "Original Path": path
            })

        data.append({
            "No":"",
            "File Name":"Total Files",
            "Original Path":len(files)
        })

    return data



def verify_password(password):

    with shelve.open(db_path) as db:

        saved = db.get("password", None)

        if not saved:
            return False, "Vault not setup"

        if saved != password:
            return False, "Wrong Password"

        return True, "Access Granted"
