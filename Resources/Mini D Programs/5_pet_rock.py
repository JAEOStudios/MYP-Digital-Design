# CLUNK INDUSTRIES PROGRAM 5: PET ROCK DAYCARE LOG
# Made for: Dwayne, who hires sitters to look after his pet rock, Rocky
# Data file: rock_log.txt (one visit per line)

print("PET ROCK DAYCARE LOG")

sitter = input("Sitter name: ")
day = input("Day of visit: ")
mood = input("Rock's mood: ")
still_rock = input("Is the rock still a rock? ")
moved = input("Did the rock move? ")
note = input("Notes: ")

with open("rock_log.txt", "a") as f:
    f.write(day + " - " + note + "\n")

print("Rock status: still a rock")
print("Full log:")
with open("rock_log.txt", "r") as f:
    print(f.read())
