# CLUNK INDUSTRIES PROGRAM 3: THE SOCK GOBLIN REGISTRY
# Made for: Mr. Fitzgerald, who believes his dryer is eating his socks
# Data file: socks.txt (one lost sock per line)

print("SOCK GOBLIN REGISTRY")
print("Commands: add, view")

command = ""
while command != "EXIT":
    command = input("Command: ")
    if command == "ADD":
        sock = input("Describe the sock: ")
        with open("socks.txt", "a") as f:
            f.write(sock + "\n")
    elif command == "VIEW":
        with open("socks.txt", "r") as f:
            for line in f:
                print(line)

print("Goodbye")
