
# EXCEEDS REQUIREMENTS: Added a feature that asks the user if they want to 
# purchase tires of the entered size. If they answer "yes", the program 
# prompts for and appends their phone number to the volumes.txt file.

import math
from datetime import date

tire_width=int(input(f"The width of a tire in mm is: "))
ratio=int(input(f"The aspect ratio of the tire is: "))
diameter=float(input(f"The diameter of the wheel is: "))

volume=(math.pi * tire_width**2 * ratio * (tire_width * ratio + 2540 * diameter)) / 10000000000

print(f"The volume of space inside a tire in litres is: {volume:.2f} ")


# DISABLING THIS SO IT DOESN'T PRINT TWICE IN MY TXT FILE
# with open("volumes.txt", "at") as file:
#     print(f"{date.today()}, {tire_width}, {ratio}, {diameter}, {volume:.2f}", file=file)


buy_tires = input("Would you like to order these tires size? (yes/no): ")
if buy_tires.lower() == "yes":
    contact=input("Please enter you phone number: ")

    with open("volumes.txt", "at") as file:
       print(f"{date.today()}, {tire_width}, {ratio}, {diameter}, {volume:.2f}, Approved, Contact:{contact}", file=file)

else:
    with open("volumes.txt", "at") as file:
        print(f"{date.today()}, {tire_width}, {ratio}, {diameter}, {volume:.2f}, Declined", file=file)

print(f"Thank you!")
