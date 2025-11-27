def count_vowels(s): 
    # Base case: If the string is empty, return 0
    if not s:
        return 0
    # Recursive case: Check if the first character is a vowel and process the rest of the string
    return (s[0].lower() in 'aeiou') + count_vowels(s[1:])
input_string = input("Enter a string")
print(count_vowels(input_string))
