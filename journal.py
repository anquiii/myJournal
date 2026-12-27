import json
import os

FILE_NAME = "journal.json"

def load_entries():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_entries(entries):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)


def display_menu(): 
    print("\n My Journal!")
    print("1. Add new entry")
    print("2. View all entries") 
    print("3. Search for entries by keyword")
    print("4. Delete entry by number")
    print("5. Exit")   

def add_entry(entries): 
    date = input("Enter data (YYYY_MM_DD): ") 
    content = input("Enter your journal entry: ") 
    entry = {"date": date, "content": content} 
    entries.append(entry) 
    print("Diary entry added.") 
    save_entries(entries)

def view_entries(entries): 
    if not entries: 
        print("No diary entires found.")
    else: 
        for i, entry in enumerate(entries, start=1): 
            print(f"\nEntry{i}:")
            print(f"Date: {entry['date']}")
            print(f"Content: {entry['content']}")

def search_entries(entries): 
    keyword = input("Enter keyword to search: ")
    found = False 
    for i, entry in enumerate(entries, start=1): 
        if keyword.lower() in entry['content'].lower(): 
            print(f"\nEntry {i}:")
            print(f"Date: {entry['date']}")
            print(f"Content: {entry['content']}")
            found = True 
        if not found: 
            print("No entries foudn with that keyword.")

def delete_entry(entries): 
    view_entries(entries) 
    try: 
        entry_number = int(input("Enter the number of the entry to delete:"))
        if 1 <= entry_number <=len(entries): 
            removed_entry = entries.pop(entry_number - 1) 
            save_entries(entries)
            print(f"Entry from {removed_entry['date']} deleted.")
        else: 
            print("Invalid entry number.")
    except ValueError: 
        print("Please enter a valid number.")

def main(): 
    entries = load_entries()
    while True: 
        display_menu()
        choice = input("Choose an option:")
        match choice: 
            case "1": 
                add_entry(entries)
            case "2": 
                view_entries(entries)
            case "3": 
                search_entries(entries)
            case "4": 
                delete_entry(entries) 
            case "5": 
                print("Goodbye")
                break
            case _: 
                print("Invalid command.")


if __name__ == "__main__" : 
    main() 










