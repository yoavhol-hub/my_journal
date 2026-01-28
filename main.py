""""Im making a journl !
the  jornul had to have this function:
Create Journal (Folder)
Create Entry (File)
Read all entrys
Delete entry/journl
  my work going to be very orgenized. Im going to use main() for the writing the body of the project

  and use utils.py to create and import func.


"""


from my_utils.utils import (
    create_journal,
    list_journals,
    delete_journal,

    new_entry,
    list_entries,
    read_entry,
    append_entry,
    overwrite_entry,
    delete_entry
)


def run_action(action, error_msg="❌ Something went wrong."):
    try:
        return action()
    except (ValueError, FileExistsError, FileNotFoundError, PermissionError) as e:
        print(f"❌ {e}")
    except Exception as e:
        print(error_msg)
        print(f"(details: {e})")
    return None

def confirm_action(prompt, word="YES"):
    ans = get_user_input(f"{prompt} (type {word} to confirm): ")
    return ans == word


def print_header():
    print("=" * 50)
    print("\nJOURNAL – Your Personal Digital Memory\n")
    print("=" * 50)

def print_separator():
    print("*"*50)

def get_user_input(prompt):
    return input(prompt).strip()

def display_main_menu():
    width = 40
    print("\n" + "=" * width)
    print("J O U R N A L".center(width))
    print("MAIN MENU".center(width))
    print("=" * width)
    print("[1] Create New Journal")
    print("[2] Open Journal")
    print("[3] View All Journals")
    print("[4] Delete Journal")
    print("[0] Exit")
    print("=" * 40)
    
def get_user_choice():
    vaild={"1","2","3","4","0"}
    while True:
        choice=get_user_input("enter your choice : ")
        if choice in vaild: 
          return choice
        print("invalid choice, pick again ")


def choose_from_list(items, title):
    if not items:
        print("Nothing to show.")
        return None

    print("\n" + title)
    i = 1
    for item in items:
        print(f"{i}) {item}")
        i += 1

    while True:
        choice = get_user_input("Enter number (0 to back): ")
        if choice == "0":
            return None
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(items):
                return items[idx]
        print("Invalid choice, try again.")



def journal_menu(journal_name):
    print(">>> ENTERED journal_menu:", journal_name)
    while True:
        print("\n" + "=" * 40)
        print(f"JOURNAL: {journal_name}".center(40))
        print("=" * 40)
        print("[1] View all entries")
        print("[2] Read Entry")
        print("[3] Create new entry")
        print("[4] Append to entry")
        print("[5] Overwrite entry")
        print("[6] Delete entry")
        print("[0] Back")
        print("=" * 40)

        choice = get_user_input("Enter your choice: ")

        
        if choice == "1":
            entries = list_entries(journal_name)
            if not entries:
                print("No entries yet.")
            else:
                i = 1
                for e in entries:
                    print(f"{i}) {e}")
                    i += 1

        
        elif choice == "2":
            entries = list_entries(journal_name)
            filename = choose_from_list(entries, "Choose entry to read:")
            if not filename:
                continue

            text = run_action(lambda: read_entry(journal_name, filename))
            if text is not None:
                print("\n" + "-" * 40)
                print(text)
                print("-" * 40)

        
        elif choice == "3":
            title = get_user_input("Entry title: ")
            content = get_user_input("Entry content: ")
            path = run_action(lambda: new_entry(journal_name, title, content))
            if path:
                print(f"✅ Created: {path}")

        
        elif choice == "4":
            entries = list_entries(journal_name)
            filename = choose_from_list(entries, "Choose entry to append:")
            if not filename:
                continue

            if not confirm_action(f"Append to '{filename}'?", word="YES"):
                print("cancelld, you have to type with upercase")
                continue

            extra = get_user_input("Text to append: ")
            run_action(lambda: append_entry(journal_name, filename, extra))
            print("✅ Appended.")

        
        elif choice == "5":
            entries = list_entries(journal_name)
            filename = choose_from_list(entries, "Choose entry to overwrite:")
            if not filename:
                continue

            if not confirm_action(f"Overwrite '{filename}'? This will ERASE it", word="YES"):
                print("Cancelled.")
                continue

            new_text = get_user_input("NEW content: ")
            run_action(lambda: overwrite_entry(journal_name, filename, new_text))
            print("✅ Overwritten.")

        
        elif choice == "6":
            entries = list_entries(journal_name)
            filename = choose_from_list(entries, "Choose entry to delete:")
            if not filename:
                continue

            if not confirm_action(f"Delete '{filename}'?", word="DELETE"):
                print("Cancelled.")
                continue

            ok = run_action(lambda: delete_entry(journal_name, filename))
            print("✅ Deleted." if ok else "❌ Not found.")

      
        elif choice == "0":
           break

        else:
            print("Invalid choice.")



def main():
  from my_utils.utils import create_journal, list_journals, delete_journal


  print_header()
  get_user_input("\nPress Enter to continue...")

  while True:
        display_main_menu()
        choice = get_user_choice()

        if choice == "1":
         name = get_user_input("Enter new journal name: ")
         path = run_action(lambda: create_journal(name))
         if path:
          print(f"✅ Journal created at: {path}")




        elif choice == "2":
            journals = list_journals()
            journal = choose_from_list(journals, "Choose journal to open:")
            if journal:
                journal_menu(journal)

        elif choice == "3":
            journals = list_journals()
            if not journals:
                print("No journals yet.")
            else:
                i = 1
                for j in journals:
                    print(f"{i}) {j}")
                    i += 1

        elif choice == "4":
            journals = list_journals()
            journal = choose_from_list(journals, "Choose journal to delete:")
            if journal:
                confirm = get_user_input(f"Type DELETE to confirm deleting '{journal}': ")
                if confirm == "DELETE":
                    ok = delete_journal(journal)
                    print("✅ Deleted." if ok else "❌ Not found.")
                else:
                    print("Cancelled.")

        elif choice == "0":
            print("Goodbye!")


if __name__ == "__main__":
   main()
