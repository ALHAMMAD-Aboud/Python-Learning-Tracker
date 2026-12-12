members = []
#Evaluat Python Confidence
def evaluate_member(confidence):

    if 80 <= confidence <= 100:
        return "Great progress!"

    elif 50 <= confidence <= 79:
        return "Good start, keep practicing!"

    else:
        return "Keep learning, you will improve!"


#Adding Memeber
def add_member():

    print("\n--- Add New Member ---")

    name = input("Enter name: ").strip()

    while name == "":
        print("Name cannot be empty!")
        name = input("Enter name: ").strip()


    while True:
        try:
            age = int(input("Enter age: "))

            if age > 0:
                break
            else:
                print("Age must be greater than 0!")

        except ValueError:
            print("Please enter a valid number!")


    field = input("Enter learning field: ").strip()

    while field == "":
        print("Learning field cannot be empty!")
        field = input("Enter learning field: ").strip()


    while True:
        try:
            confidence = int(input("Python confidence (0-100): "))

            if 0 <= confidence <= 100:
                break
            else:
                print("Enter a number between 0 and 100!")

        except ValueError:
            print("Please enter a valid number!")


    topics = []

    print("\nEnter at least 3 Python topics:")

    while len(topics) < 3:

        topic = input(f"Topic {len(topics) + 1}: ").strip()

        if topic != "":
            topics.append(topic)
        else:
            print("Topic cannot be empty!")


    while True:

        adding_choice = input("Add another topic? (yes/no): ").lower().strip()

        if adding_choice == "yes":

            topic = input(f"Topic {len(topics) + 1}: ").strip()

            if topic != "":
                topics.append(topic)
            else:
                print("Topic cannot be empty!")

        elif adding_choice == "no":
            break

        else:
            print("Please enter yes or no!")

    # Store member information
    member = {
        "name": name,
        "age": age,
        "field": field,
        "confidence": confidence,
        "topics": topics
    }

    members.append(member)

    print("\nMember added successfully!")


# View all members
def view_members():

    print("\n--- Members List ---")

    if len(members) == 0:
        print("No members found.")
        return

    for i, member in enumerate(members, start=1):

        print(f"\n--- Member {i} ---")

        print("Name:", member["name"])
        print("Age:", member["age"])
        print("Field:", member["field"])
        print("Python confidence:", member["confidence"])

        print("Topics:", ", ".join(member["topics"]))

        print("Evaluation:",
              evaluate_member(member["confidence"]))


# Save report to a text file
def save_report():

    if len(members) == 0:
        print("No members to save.")
        return

    try:
        with open("learning_report.txt", "w", encoding="utf-8") as file:

            file.write("PYTHON LEARNING TRACKER REPORT\n")
            file.write("=" * 35 + "\n")

            for i, member in enumerate(members, start=1):

                file.write(f"\n--- Member {i} ---\n")

                file.write(f"Name: {member['name']}\n")
                file.write(f"Age: {member['age']}\n")
                file.write(f"Field: {member['field']}\n")

                file.write(
                    f"Python confidence: {member['confidence']}\n"
                )

                file.write(
                    "Topics: " + ", ".join(member["topics"]) + "\n"
                )

                file.write(
                    "Evaluation: "
                    + evaluate_member(member["confidence"])
                    + "\n"
                )

        print("\nReport saved: learning_report.txt")

    except OSError:
        print("Error saving the report!")


# Main program
while True:

    print("\n")
    print("    PYTHON LEARNING TRACKER")


    print("""
    1. Add member
    2. View members
    3. Save report
    4. Exit """)

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        add_member()

    elif choice == "2":
        view_members()

    elif choice == "3":
        save_report()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option! Please choose 1-4.")