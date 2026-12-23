word = input("Enter the string to check the palindrome: ")
clean = word.lower()
reversed_word = clean[::-1]
#reversed_word = reversed(clean)
#print(reversed_word)
#print(type(reversed_word))

# IMPORTANT FORMULA text[start:stop:step] clean[start(():) meaning form 0):stop(mentioning where to stop if use this (:)meaning entire string):step(how the string move like after droping 1 or 2 if you add -1 it means till last)]
print(clean)
print(clean[1:6:2])
#if clean == reversed_word:
if clean == reversed_word:
    print(f"The entered string {word} is a palindrome!")
else:
    print(f"The String {word} is not a Palindrome")
