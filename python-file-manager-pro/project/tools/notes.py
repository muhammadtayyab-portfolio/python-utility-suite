import shelve
import datetime
from pathlib import Path


db_path = str(Path(__file__).parent.parent / "db" / "notes_db")


def add_note(title, content):

    with shelve.open(db_path) as db:

        notes = db.get("notes", [])

        note = {
            "title": title,
            "content": content,
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        notes.append(note)
        db["notes"] = notes

    data = [
        {"No":1, "Field":"Title", "Value":title},
        {"No":2, "Field":"Content", "Value":content},
        {"No":3, "Field":"Status", "Value":"Note Added ✅"}
    ]

    return data


def list_notes():

    with shelve.open(db_path) as db:

        notes = db.get("notes", [])

        if not notes:
            raise ValueError("No notes found")

        data = []

        for i, note in enumerate(notes,1):

            data.append({
                "No": i,
                "Title": note["title"],
                "Date": note["date"]
            })

    return data


def search_note(keyword):

    with shelve.open(db_path) as db:

        notes = db.get("notes", [])

        results = []

        for note in notes:
            if keyword.lower() in note["title"].lower():

                results.append({
                    "Title": note["title"],
                    "Content": note["content"],
                    "Date": note["date"]
                })

        if not results:
            raise ValueError("Note not found")

    data = []

    for i, note in enumerate(results,1):

        data.append({
            "No": i,
            "Title": note["Title"],
            "Content": note["Content"],
            "Date": note["Date"]
        })

    return data


def delete_note(title):

    with shelve.open(db_path) as db:

        notes = db.get("notes", [])

        new_notes = []

        for note in notes:
            if note["title"] != title:
                new_notes.append(note)

        if len(notes) == len(new_notes):
            raise ValueError("Note not found")

        db["notes"] = new_notes

    data = [
        {"No":1,"Field":"Title","Value":title},
        {"No":2,"Field":"Status","Value":"Deleted ✅"}
    ]

    return data


def view_note(title):

    with shelve.open(db_path) as db:

        notes = db.get("notes", [])

        found = None

        for note in notes:
            if note["title"] == title:
                found = note
                break

        if not found:
            raise ValueError("Note not found")

    data = [
        {"No":1,"Field":"Title","Value":found["title"]},
        {"No":2,"Field":"Date","Value":found["date"]},
        {"No":3,"Field":"Content","Value":found["content"]}
    ]

    return data