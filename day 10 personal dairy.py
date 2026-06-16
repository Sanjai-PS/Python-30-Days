import os 

def write_entry():
    date = input("Enter the date (DD-MM-YYYY): ")
    entry = input("Write your diary entry: ")
    with open("diary.txt", "a") as f:
        f.write(f"[{date}] {entry}\n")

def read_all_entries():
    if os.path.exists("diary.txt"):
        with open("diary.txt", "r") as f:
            entries = f.readlines()
            for entry in entries:
                print(entry.strip())
    else:
        print("No diary entries found.")

def search_entries():
    if os.path.exists("diary.txt"):
        search_term = input("Enter search term: ")
        with open("diary.txt", "r") as f:
            entries = f.readlines()
            found = False
            for entry in entries:
                if search_term.lower() in entry.lower():
                    print(entry.strip())
                    found = True
            if not found:
                print("No matching entries found.")
    else:
        print("No diary entries found.")

def main():
    while True:
        print(f"""======= Personal Diary =======
            1. Write a new entry
            2. Read all entries
            3. Search entries
            4. Exit""")
        
        ch = input("Enter your choice: ")
        
        if ch == '1':
            write_entry()
        elif ch == '2':
            read_all_entries()
        elif ch == '3':
            search_entries()
        elif ch == '4':
            print("Exiting the diary. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()