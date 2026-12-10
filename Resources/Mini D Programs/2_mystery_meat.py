# CLUNK INDUSTRIES PROGRAM 2: MYSTERY MEAT FEEDBACK SYSTEM
# Made for: Chef Gristle, who runs the cafeteria and wants to know
#           whether anyone actually likes Mystery Meat Monday
# Data file: ratings.txt (one rating per line)

print("MYSTERY MEAT FEEDBACK SYSTEM")

name = input("What is your full name? ")
grade = input("What grade are you in? ")
rating = int(input("Rate today's meat: "))

with open("ratings.txt", "a") as f:
    f.write(str(rating))
    f.write("\n")

print("Thank you", name, "your feedback has been noted.")
print("Here are all the ratings ever:")

total = 0
count = 0
with open("ratings.txt", "r") as f:
    for line in f:
        print(line)
        total = total + int(line)
        count = count + 1

print("Average:", total / count)
