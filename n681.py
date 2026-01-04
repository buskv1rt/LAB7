def remove_duplicates(numbers):
    seen = set()
    result = []
    for num in numbers:
        if num not in seen:
            result.append(num)
            seen.add(num)
    return result
numbers = list(map(int, input().split()))
print(*remove_duplicates(numbers))