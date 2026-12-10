# CLUNK INDUSTRIES PROGRAM 4: CHAD'S PUSH-UP COUNTER
# Made for: Chad, who says he does 100 push-ups a day and would like proof
# Data file: pushups.txt (one day's push-ups per line)

print("CHAD'S PUSH-UP COUNTER")
print("Type y after every push-up. Type n when you're done.")

count = 0
answer = input("Push-up? (y/n) ")
while answer == "y":
    count = count + 1
    answer = input("Push-up? (y/n) ")

print("You did", count, "push-ups")

with open("pushups.txt", "a") as f:
    f.write(str(count))
    f.write("\n")

with open("pushups.txt", "r") as f:
    print(f.read())
