
# Campus Slang Dictionary

slang = {
    "OP": "Overpowered",
    "GG": "Good Game",
    "Scene": "What's the plan?",
    "Chapri": "Someone with flashy behaviour",
    "Bakchodi": "Nonsense or casual joking"
}

while True:

    print("\n--- CAMPUS SLANG DICTIONARY ---")
    print("1. Search Slang")
    print("2. Add New Slang")
    print("3. Display All Slang")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        word = input("Enter slang to search: ").strip().lower()

        if word in slang:
            print("Meaning:", slang[word])
        else:
            print("Slang not found!")

    elif choice == "2":
        word = input("Enter new slang: ").strip().lower()
        meaning = input("Enter its meaning: ").strip()

        if word in slang:
            print("Slang already exists!")
        else:
            slang[word] = meaning
            print("Slang added successfully!")

    elif choice == "3":
        for word, meaning in slang.items():
            print(word, ":", meaning)

    elif choice == "4":
        print("Thank you for using the dictionary!")
        break

    else:
        print("Invalid choice! Try again.")
