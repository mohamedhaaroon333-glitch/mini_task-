import random
secret_number= random.randint(1,15)
print("WEELCOME TO OUR GUSSES THE NUMBER!")
print("GUESS THE NUMBER FROM 1 TO 15")
while True:
    guess=int(input("Enter A Number:"))
    if secret_number==guess:
        print("Hurry! Your Are Correct!")
    elif guess<secret_number:
        print("Too Low But Not Far Come On Lets Do It")
    else:
        print("too high try to guess it !!!")
        