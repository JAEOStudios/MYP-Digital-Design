# CLUNK INDUSTRIES PROGRAM 7: ZOMBIE BEAN BUNKER
# Made for: Doug, who is ready for the zombie apocalypse and counts his
#           cans of beans every day, just in case
# Data file: beans.txt (the number of cans in the bunker)

print("ZOMBIE BEAN BUNKER")

with open("beans.txt", "r") as f:
    cans = f.read()

print("Cans in the file:", cans)
print("Do the math yourself, then type the new total.")

new_total = input("New total: ")

with open("beans.txt", "w") as f:
    f.write(new_total)

print("Saved", new_total, "cans")
print("Stay safe out there.")
