text = input("Enter the text : ")
vowels = {'a','e','i','o','u'}
count = 0
for ch in text.lower():
    if ch in vowels:
        count += 1

print(f"Vowels are in the string {count}")
