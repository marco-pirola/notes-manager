import json

try:
    with open("notes.json", "r") as file:
        notes = json.load(file)

except FileNotFoundError:
    notes = []
    
except json.JSONDecodeError:
    notes = []


while True:

    print("1. Add note")
    print("2. Show notes")
    print("3. Delete note")
    print("4. Exit")

    choose = int(input("Choose an option: "))

    if choose == 1:
        note = input("Enter the note: ")

        notes.append(note)

        with open("notes.json", "w") as file:
            json.dump(notes, file, indent=4)

        print("Note added!")

    elif choose == 2:

        for n, note in enumerate(notes, start=1):
            print(f"{n}. {note}")

    elif choose == 3:

        for n, note in enumerate(notes, start=1):
            print(f"{n}. {note}")

        del_note = int(input(f"Enter the note to delete: 1-{len(notes)}: "))

        notes.pop(del_note - 1)

        with open("notes.json", "w") as file:
            json.dump(notes, file, indent=4)

        print("Note deleted!")

    elif choose == 4:
        print("Program finished.")
        break