Python Learning Tracker

1. Project Overview

Python Learning Tracker is a console-based application developed using Python. It helps manage Members and track their learning information, providing basic evaluation and reporting features.



2. Implemented Features

The application currently provides the following features:

- Add New Members: Register a new Member by entering their personal and learning information.
- Input Validation: Validate user input to prevent invalid data.
- Members Information Management: Store Members details, including:
  - Name
  - Age
  - Learning Field
  - Confidence Level (0–100)
  - Learning Topics (at least 3 topics)
- View Members: Display the information of all registered Members.
- Members Evaluation: Evaluate Members based on their provided information.
- Generate Reports: Create a text file containing a learning report.

3. Technologies and Concepts Used

This project uses Python and several fundamental programming concepts:

- Variables and Data Types
- Lists and Dictionaries
- Functions
- Loops
- Conditional Statements
- Exception Handling ("try/except")
- File Handling ("open", "write")

External Libraries: No external libraries are required.

4. How to Run the Project


Run The Program
- Using Terminal Choose one of the available options: add a member, view members, save a report, or exit the program. If you choose to add a member, you must provide their details, including their name, age, the subject they are studying, their self-assessed level of understanding of Python, and at least three topics they have learned. You will then be prompted to decide whether to add another topic; if you select "yes," you can add one, while selecting "no" will complete the member-addition process. A confirmation message—"Member added successfully"—will appear, and you will be returned to the main menu, from where you can add another member, view the list of members, save a report, or exit the program.

Navigate to the project directory and execute:

learning_tracker.py


5. Future Improvements

The following features could be added in future versions:


- Update Members Information: Allow users to edit previously registered Member details.
- Delete Members: Add an option to remove Member from the system.
- Search Functionality: Search for Members by name or other information.
- Advanced Evaluation: Develop a more detailed evaluation system based on learning progress.
- Improved User Interface: Create a graphical user interface (GUI) instead of relying only on the terminal.
- Export Reports: Allow reports to be exported in formats such as PDF or CSV.

---
