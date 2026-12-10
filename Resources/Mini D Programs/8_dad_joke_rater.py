# CLUNK INDUSTRIES PROGRAM 8: DAD JOKE GROAN-O-METER
# Made for: Mr. Ramirez, who wants to know which of his jokes makes his
#           family groan the loudest
# Data file: jokes.txt (one joke per line)

print("DAD JOKE GROAN-O-METER")

joke = input("Type the joke: ")

r1 = int(input("Rating? "))
r2 = int(input("Rating? "))
r3 = int(input("Rating? "))
r4 = int(input("Rating? "))

with open("jokes.txt", "a") as f:
    f.write(joke + "\n")

print("Total groans:", r1 + r2 + r3 + r4)
