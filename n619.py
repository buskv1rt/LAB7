def is_vowel(letter):
    vowels = "aeiouyAEIOUY"
    return letter in vowels
if __name__ == "__main__":
    letter = input().strip()
    print(is_vowel(letter))