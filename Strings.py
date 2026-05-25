"""Take a sentence as input — count vowels, count words, reverse words order, check if it is a palindrome (ignoring case/space)."""
sentence=input("Enter A Sentence")
sentence=sentence.strip().lower()
reverse_word=sentence[::-1]
if sentence==reverse_word:
    print("The Given Word Is Palindrome!")
else:
    print("The Give word Is Not A Palindrome!")
vowles="aeiou"
c=0
v=0
for ch in sentence:
    if ch.isalpha():
        if ch in vowles:
            v+=1
        else:
            c+=1
print(f"Number Of vowles Is {v}")
print(f"NUmber Of consents is {c}")
