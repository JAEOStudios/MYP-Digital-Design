# CLUNK INDUSTRIES PROGRAM 6: THE EXCUSE-O-METER
# Made for: Mr. Hargrove, who has heard "my dog ate my homework"
#           more times than he can count
# Data file: excuses.txt (one excuse per line)

print("EXCUSE-O-METER")

excuse = input("Excuse: ")

with open("excuses.txt", "a") as f:
    f.write(excuse + "\n")

print("Excuse saved. Here is every excuse so far:")

excuses = []
with open("excuses.txt", "r") as f:
    for line in f:
        excuses.append(line.strip())

for i in range(len(excuses)):
    print(i, excuses[i])
