import os
from datetime import datetime
import shutil
from pathlib import Path





BASE_DIR = Path(__file__).resolve().parent / "Journals"  

def ensure_base_folder():
    if not os.path.exists(BASE_DIR):
        os.makedirs(BASE_DIR)
        print(f"created base folder:{BASE_DIR}/")

def create_journal(journal_name: str) -> str:
    ensure_base_folder()
    journal_name= journal_name.strip()
    if not journal_name:
        raise ValueError("Journal name cannot be empty.")
    journal_path= os.path.join(BASE_DIR,journal_name)
    if os.path.exists(journal_path):
        raise FileExistsError("journal allredy exists please choose a new name")
    os.makedirs(journal_path)
    return journal_path

def list_journals():
    if not BASE_DIR.is_dir():
        return []
    return [p.name for p in BASE_DIR.iterdir() if p.is_dir()]


def new_entry(journal_name: str, title: str, content: str) -> str:
    journal_path = os.path.join(BASE_DIR, journal_name)
    if not os.path.isdir(journal_path):
        if os.path.exists(journal_path):
         raise FileExistsError("Journal already exists. Please choose a new name.")


    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_title = "".join(ch for ch in title.strip() if ch.isalnum() or ch in (" ", "_", "-")).strip()
    if not safe_title:
        safe_title = "entry"

    filename = f"{timestamp}_{safe_title}.txt"
    file_path = os.path.join(journal_path, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"Title: {title.strip()}\n")
        f.write(f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 40 + "\n")
        f.write(content.strip() + "\n")

    return file_path

def choose_journal(get_user_input_func):
    journals = list_journals()
    if not journals:
        print("❌ No journals found. Create a journal first.")
        return None

    print("\nAvailable journals:")
    for i, name in enumerate(journals, start=1):
        print(f"[{i}] {name}")

    while True:
        choice = get_user_input_func("Choose journal number: ")
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(journals):
                return journals[idx]
        print("Invalid number, try again.")


def delete_journal(journal_name: str) -> bool:
    journal_name = journal_name.strip()
    path = BASE_DIR / journal_name

    if not path.is_dir():
        return False

    shutil.rmtree(path)
    return True


def list_entries(journal_name: str):
    journal_path = os.path.join(BASE_DIR, journal_name)
    if not os.path.isdir(journal_path):
        return []

    files = []
    for name in os.listdir(journal_path):
        full_path = os.path.join(journal_path, name)
        if os.path.isfile(full_path) and name.lower().endswith(".txt"):
            files.append(name)

    files.sort()
    return files


def read_entry(journal_name: str, filename: str) -> str:
    path = os.path.join(BASE_DIR, journal_name, filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def append_entry(journal_name: str, filename: str, extra_text: str):
    path = os.path.join(BASE_DIR, journal_name, filename)
    with open(path, "a", encoding="utf-8") as f:
        f.write("\n" + extra_text.strip() + "\n")

def overwrite_entry(journal_name: str, filename: str, new_text: str):
    path = os.path.join(BASE_DIR, journal_name, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_text.strip() + "\n")

def delete_entry(journal_name: str, filename: str) -> bool:
    path = os.path.join(BASE_DIR, journal_name, filename)
    if not os.path.isfile(path):
        return False
    os.remove(path)
    return True



