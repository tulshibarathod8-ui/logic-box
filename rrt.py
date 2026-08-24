print("Welcome to the Pattern Generator and Number Analyzer!\n")

while True:
    print()
    print("Select an option: ")
    print("1. Right-angled Triangle")
    print("2. Pyramid")
    print("3. Left-angled Triangle")
    print("4. Analyze a Range of Numbers")
    number = int(input("Enter your choice: "))

    if (number == 1):
        number = int(input("Enter the number of rows for the pattern: "))

        if (number <= 0):
            print("Error: numberr of pattern must be positive.")
            continue
        print()
        print("Pattern: ")

        for i in range(1, number+1):
            for j in range(i):
                print("* ", end="")
            print()

    elif(number == 2): 
        number = int(input("Enter the number of rows for the pattern: "))

        if (number <= 0):
            print("Error: number of pattern must be positive.")
            continue
        print()
        print("Pattern: ")

        for i in range(1, number + 1):
            for j in range(number - i):
                print(" ", end="")
            for j in range(i):
                print("* ", end="")

            print()

    elif(number == 3): 
        number = int(input("Enter the number of rows for the pattern: "))

        if (number <= 0):
            print("Error: number of pattern must be positive.")
            continue
        print()
        print("Pattern: ")

        for i in range(1, number + 1):
            for j in range(1, number - i +1):
                print(" ", end="")
            for j in range(1, i + 1):
                print("*", end="")

            print()

    elif (number == 4):
        print()
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))

        if(start > end):
            print("Error: Start of the range must be less than or equal to the end.")
            continue

        total = 0

        for number in range(start, end + 1):
            if (number % 3 == 0):
                print("Number", number, "is Even")
            else:
                print("Number", number, "is Odd")

            total += number
        print("Sum of all numbers from", start, "to", end, "is:", total)

        print()

    elif (number == 5):

        print("Thank you for using the Pattern Generator and Number Analyzer!")
        break