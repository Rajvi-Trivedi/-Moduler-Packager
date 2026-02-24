import datetime
import time
import random
import uuid
import math

while True:
    print("================================")
    print("Welcome to Multi-Utility Toolkit")
    print("================================")
    print("Choose an Option")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")

    choice = int(input("Enter Your Choice: "))

    # ========== DATETIME MENU ==========
    if choice == 1:
        while True:
            print("\nDatetime and Time Operations:")
            print("1. Current Date and Time")
            print("2. Difference between two dates/times")
            print("3. Format date into Custom Format")
            print("4. Stopwatch")
            print("5. Countdown Timer")
            print("6. Back to Main Menu")

            choice1 = int(input("Enter Your Choice: "))

            if choice1 == 1:
                dt = datetime.datetime.now()
                print("Current Date and Time:", dt) 

            elif choice1 == 2:
                first = input("Enter the first date (YYYY-MM-DD): ")
                second = input("Enter the second date (YYYY-MM-DD): ")
                f = datetime.datetime.strptime(first, "%Y-%m-%d")
                s = datetime.datetime.strptime(second, "%Y-%m-%d")
                difference = s - f
                print("Difference:", difference.days, "days")

            elif choice1 == 3:
                date = input("Enter date (YYYY-MM-DD): ")
                d = datetime.datetime.strptime(date, "%Y-%m-%d")
                print("Formatted Date:", d.strftime("%A,%d %b %Y"))

            elif choice1 == 4:
                input("Press enter to start stopwatch...")
                start = time.time()
                input("Press enter to stop stopwatch...")
                end = time.time()
                print("Elapsed Time:", round(end - start, 2), "seconds")

            elif choice1 == 5:
                sec = int(input("Enter countdown time in seconds: "))
                while sec:
                    mins, sec = divmod(sec, 60)
                    timer = f"{mins:02}:{sec:02}"
                    print(timer, end="\r")
                    time.sleep(1)
                    sec -= 1
                print("Time's up!")

            elif choice1 == 6:
                break
            else:
                print("Invalid choice!")

    # ========== MATHEMATICS MENU ==========
    elif choice == 2:
        while True:
            print("\nMathematical Operations:")
            print("1. Calculate Factorial")
            print("2. Solve Compound Interest")
            print("3. Trigonometric Calculations")
            print("4. Area of Geometric Shapes")
            print("5. Back to Main Menu")

            choice2 = int(input("Enter Your Choice: "))

            if choice2 == 1:
                num = int(input("Enter a number: "))
                print(f"Factorial: {math.factorial(num)}")

            elif choice2 == 2:
                principal = float(input("Enter principal amount: "))
                rate = float(input("Enter rate of interest (in %): "))
                timep = float(input("Enter time (in years): "))
                n = int(input("Enter number of times interest compounded per year: "))
                amount = principal * (1 + rate / (100 * n)) ** (n * timep)
                print(f"Compound Interest = {round(amount - principal, 2)}")
                print(f"Total amount = {round(amount, 2)}")

            elif choice2 == 3:
                angle = float(input("Enter angle in degrees: "))
                rad = math.radians(angle)
                print(f"sin({angle}) = {round(math.sin(rad),4)}")
                print(f"cos({angle}) = {round(math.cos(rad),4)}")
                print(f"tan({angle}) = {round(math.tan(rad),4)}")

            elif choice2 == 4:
                while True:
                    print("\nGeometric Shapes:")
                    print("1. Area of Circle")
                    print("2. Area of Rectangle")
                    print("3. Area of Triangle")
                    print("4. Back")

                    choice3 = int(input("Enter Your Choice: "))

                    if choice3 == 1:
                        r = float(input("Enter radius: "))
                        print(f"Area of Circle = {round(math.pi * r * r, 2)}")

                    elif choice3 == 2:
                        l = float(input("Enter length: "))
                        w = float(input("Enter width: "))
                        print(f"Area of Rectangle = {l * w}")

                    elif choice3 == 3:
                        b = float(input("Enter base: "))
                        h = float(input("Enter height: "))
                        print(f"Area of Triangle = {0.5 * b * h}")

                    elif choice3 == 4:
                        break
                    else:
                        print("Invalid choice!")

            elif choice2 == 5:
                break
            else:
                print("Invalid choice!")

    # ========== RANDOM MENU ==========
    elif choice == 3:
        while True:
            print("\nRandom Data Generation:")
            print("1. Random Integer (1-100)")
            print("2. Random Choice from List")
            print("3. Back to Main Menu")

            choice3 = int(input("Enter Your Choice: "))

            if choice3 == 1:
                print("Random Number (1-100):", random.randint(1, 100))

            elif choice3 == 2:
                items = ["apple", "banana", "cherry"]
                print("Random Choice:", random.choice(items))

            elif choice3 == 3:
                break
            else:
                print("Invalid choice!")

    # ========== UUID MENU ==========
    elif choice == 4:
        while True:
            print("\nUUID Generator:")
            print("1. Generate UUID v4")
            print("2. Back to Main Menu")

            choice4 = int(input("Enter Your Choice: "))

            if choice4 == 1:
                print("Generated UUID:", uuid.uuid4())
            elif choice4 == 2:
                break
            else:
                print("Invalid choice!")

    # ========== FILE MENU ==========
    elif choice == 5:
        while True:
            print("\nFile Operations:")
            print("1. Create Sample File")
            print("2. Read File")
            print("3. Back to Main Menu")

            choice5 = int(input("Enter Your Choice: "))

            if choice5 == 1:
                filename = r"C:\RNW-PROJECTS\demo.txt"
                with open(filename, "w") as f:
                    f.write("This is a test file.")
                print(f"File '{filename}' created successfully!")

            elif choice5 == 2:
                filename = r"C:\RNW-PROJECTS\demo1.txt"
                try:
                    with open (filename, "r") as f:
                        print("File Content:\n", f.read())
                except FileNotFoundError:
                    print("File not found!")

            elif choice5 == 3:
                break
            else:
                print("Invalid choice!")

    # ========== DIR MENU ==========
    elif choice == 6:
        while True:
            print("\nExplore Module Attributes:")
            print("1. Show attributes of a module")
            print("2. Back to Main Menu")

            choice6 = int(input("Enter Your Choice: "))

            if choice6 == 1:
                module = input("Enter module name (e.g., math, os): ")
                try:
                    import_module = __import__(module)
                    print(dir(import_module))
                except ModuleNotFoundError:
                    print("Module Not Found!")

            elif choice6 == 2:
                break
            else:
                print("Invalid choice!")

    # ========== EXIT ==========
    elif choice == 7:
        print("Thank You for Using The Multi-Utility Toolkit. Goodbye!")
        break
    else:
        print("Invalid choice!")