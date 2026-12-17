+

2 + # Simple Python Chatbot

3

+

4 + ## Project Description

5

+ This is a simple text-based chatbot developed using Python.

6 + It interacts with users and provides predefined responses

7 to common messages.

8

+

9 + ## Objectives

10 + To understand basic Python programming.

11 + To learn conditional statements and loops.

12 + To develop a simple chatbot using Python.

13

+

14 + ## Features

15 + Welcomes the user by name.

16 + Responds to greetings.

17 + Answers common questions.

18 + Responds to thank you messages.

19 + Handles unsupported inputs.

20 + Continues conversation until the user exits.

21

+

22 + ## Technologies Used

23 Python 3

24 + Visual Studio Code

25

26 + ## Python Concepts Used

27 + Variables

28 + Input and Output

29 + If-elif-else statements

30 + While loop

+String methods

33

+

34 + ## How to Run

35

+ 1. Install Python 3.

36 + 2. Open the project folder in VS Code.

37

+ 3. Open the terminal.

38

+ 4. Run the command:

39 +

40

+ python chatbot.py

41

+

42 + ## Developer

43

+ Created as part of a Python project assignment.

chatbot.py

@@ -0,0 +1,41 @@

1 + print("Welcome to AI Chatbot!")

2

3 + name = input("Please enter your name: ").strip()

4

+

5 + print("Hello", name)

6 + print("How can I help you?")

7

8

while True:

9 + message = input("You: ")

10

11

12


31 + Break statement

32 + String methods
