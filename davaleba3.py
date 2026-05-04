#task 1


age = int(input("Enter your age: "))

if 0 <= age <= 12:
    category = "Child"
elif 13 <= age <= 19:
    category = "Teenager"
elif 20 <= age <= 64:
    category = "Adult"
else:
    category = "Senior"

print("You are a:", category)



#task 2


score = float(input("Enter your score: "))
attendance = float(input("Enter your attendance (%): "))

if score > 60 and attendance > 75:
    print("Passed")
else:
    print("Failed")



#task 3


is_student = input("Are you a student? (yes/no): ")
is_member = input("Are you a member? (yes/no): ")

if is_student == "yes" and is_member == "yes":
    print("You have an additional discount")
elif is_student == "yes" or is_member == "yes":
    print("You have a discount")
else:
    print("You have no discount")



#task 4

username = input("Enter a username: ")

if 3 <= len(username) <= 20 and username.isalnum():
    print("Username is valid")
else:
    print("Username is invalid")