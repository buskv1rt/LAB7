def two_letter_combinations(digits):
    string_maps = {
        '1': 'abc',
        '2': 'def',
        '3': 'ghi',
        '4': 'jkl',
        '5': 'mno',
        '6': 'pqrs',
        '7': 'tuv',
        '8': 'wxy',
        '9': 'z'
    }
    chars1 = string_maps[digits[0]]
    chars2 = string_maps[digits[1]]
    result = [c1 + c2 for c1 in chars1 for c2 in chars2]
    return result
while True:
    digits = input()
    if not digits:
        break
    print(two_letter_combinations(digits))