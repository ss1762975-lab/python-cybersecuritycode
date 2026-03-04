#password list check
password = "Spring"

with open(r"C:\Users\ROSHNI\Downloads\seasons.txt", "r") as file:
 for line in file:
    guess = line.strip()

    if guess == password:
        print("Password found:", guess)
        break
        #program