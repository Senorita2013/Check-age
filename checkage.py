def check_age():
    try:
        age_input = input("Enter your age:")

        age = int(age_input)

        if age % 2 == 0:
            print("Your age is a even number")
        else:
            print("Your age is a odd number")

    except ValueError:
        print("ValueError: Please enter a valid whole number for age")

check_age()