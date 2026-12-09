def print_unique(numbers):
    # Збереження лише першого входження кожного числа
    unique_numbers = []
    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)
    print(*unique_numbers)


numbers = list(map(int, input().split()))
print_unique(numbers)