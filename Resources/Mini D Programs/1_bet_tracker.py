# CLUNK INDUSTRIES PROGRAM 1: THE BET TRACKER 3000
# Made for: Uncle Larry, who says he is "basically breaking even"
# Data file: bets.txt (one number per line: how much Larry won or lost on each bet)

print("BET TRACKER 3000")
print("Loading...")
print("Loading...")
print("Loading...")

a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))

change = b - a

sure = input("Are you sure? Type YES to save: ")
if sure == "YES":
    with open("bets.txt", "w") as f:
        f.write(str(change))
        f.write("\n")
    print("Saved.")

total = 0
with open("bets.txt", "r") as f:
    for line in f:
        total = total + int(line)

print(total)
