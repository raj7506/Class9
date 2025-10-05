print("Select your ride: ")
print("1. Bike\n 2. Car")
choice = int(input("Enter your choice: "))
if choice==1:
    print("What type of bike do you need:")
    print("1. scooter\n 2. scooty")
    choice2 = int(input("Enter your choice: "))
    if choice2==1:
        print("You have selected scooter")
    else:
        print("You selected scooty")
elif choice==2:
    print("What type of car:")
    print("1.SUV\n 2.Vowkswagon")
    choice3 = int(input("Enter your choice: "))
    if choice3==1:
        print("You have selected SUV")
    else:
        print("You have selected vowkswagon")
else:
    print("Wrong option")