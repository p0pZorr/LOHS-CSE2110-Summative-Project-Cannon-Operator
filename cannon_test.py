import math

RESULT = "somthing wrong"
G = 9.81

def menu():
    print("Welcome to Cannon Operator!")
    print("""
Scenario 1
Cannon is horizontal to water 
    ___
    |  \\
    |   \\
    |    \\
Scenario 2
Parabolic to a level boat
       ___
      /   \\
     /     \\
    /       \\
Scenario 3
Parabolic to a smaller boat far away 
     ___
    /   \\
    |    \\
    |     \\
""")
    choice = input("Enter the scenario number: ")
    return int(choice)

def menu2():
    print("""
    What do you want to know?
    
    1. Distance by giving Height and Speed
    
     2. Speed by giving Height and Distance
    
      3. Height by giving Speed and Distance
    
    """)
    choice2 = input("Enter the type of scenario 1 : ")
    return int(choice2)

#it is asking for input
def askNum(nameOfOperation):
    NUMBER = input(f"enter a {nameOfOperation}: ")
    return int(NUMBER)


#it is calculation
def afterMath(height, speed, angle, distance, choice2):
    if choice2 == 1:
        return calc1(height, speed)
    elif choice2 == 2:
        return calc1_2(distance, height)
    elif choice2 == 3:
        return calc1_3(distance, speed)
    else:
        return calc3(speed, height, angle)

def calc1(height, speed):
    TIME = ((2 * height) / G) ** 0.5
    RESULT = speed * TIME
    return round(RESULT, 2)

def testcalc1():
    value = calc1(60,45)
    if value != 157.39:
        print(f"wrong result {value}, should be 157.39")

def calc1_2(distans, height):
    TIME = ((2 * height) / G) ** 0.5
    SPEED = distans / TIME
    return round(SPEED, 2)

def testcalc1_2():
    value = calc1_2(157.39,60)
    if value != 45:
        print(f"wrong result {value}, should be 45")

def calc1_3(distans, speed):
    TIME = distans / speed
    HEIGHT = ((TIME ** 2) * G) / 2
    return round(HEIGHT, 0)

def testcalc1_3():
    value = calc1_3(157.39,45)
    if value != 60:
        print(f"wrong result {value}, should be 60")

def calc2(angle, speed):
    speedH = speed * math.cos(math.radians(angle))
    speedV = speed * math.sin(math.radians(angle))
    H = (speedV ** 2) / (G * 2)
    TIME = ((2 * H) / G) ** 0.5
    distans = speedH * TIME
    distans = distans * 2
    return round(distans, 2)

def testcalc2():
    value = calc2(50,45)
    if value != 203.29:

        print(f"wrong result {value}, should be 203.29")
def calc3(angle, height, speed):
    speedH = speed * math.cos(math.radians(angle))
    speedV = speed * math.sin(math.radians(angle))
    H = (speedV ** 2) / (G * 2)
    TIME = ((2 * H) / G) ** 0.5
    distans = speedH * TIME
    TIME2 = ((2 * (H + height)) / G) ** 0.5
    distans2 = speedH * TIME2
    END = distans + distans2
    return round(END, 2)

def testcalc3():
    value = calc3(60,45)
    if value != 163.13:
        print(f"wrong result {value}, should be 163.13")

def repeat():
    print("Do you want to repeat? Y/N")
    ASK = input("")
    return ASK

testcalc1_3()
height = 0
speed = 0
angle = 0
distance = 0
choice = 0
choice2 = 0
if True:
    choice = menu()
    if choice == 1:
        choice2 = menu2()
        if choice2 == 1:
            height = int(askNum("height of cannon (m)"))
            speed = int(askNum("horizontal speed of cannonball (m/s)"))
            distance = 0
        elif choice2 == 2:
            height = int(askNum("height of cannon (m)"))
            distance = int(askNum("distance of cannonball (m)"))
            speed = 0
        elif choice2 == 3:
            speed = int(askNum("speed of cannonball (m/s)"))
            distance = int(askNum("distance of cannonball (m)"))
            height = 0
        else:
            print("Please enter a valid number")
    elif choice == 2:
        speed = int(askNum("spead of cannonball (m/s)"))
        angle = int(askNum("angle of cannon (degrees)"))

    elif choice == 3:
        height = int(askNum("height of cannon (m)"))
        speed = int(askNum("spead of cannonball (m/s)"))
        angle = int(askNum("angle of cannon (degrees)"))
    else:
        print("Please enter a valid number")
    RESULT = afterMath(height, speed, angle, distance, choice2)
    print(f"result in scenario {choice} is {RESULT}" )
    ASK = repeat()
    if ASK == "Y" or ASK == "y" or ASK == "":
        menu()


