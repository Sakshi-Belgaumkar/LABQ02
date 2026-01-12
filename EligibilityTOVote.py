def check_voting_eligibility(age):
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")


try:
    age = int(input("Enter your age: "))
    check_voting_eligibility(age)
except ValueError:
    print("Please enter a valid number.")
