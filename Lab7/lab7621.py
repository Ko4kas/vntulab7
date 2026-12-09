def print_longest(first_word, second_word):
    # Порівняння довжин слів і виведення довшого
    if len(first_word) > len(second_word):
        print(first_word)
    elif len(second_word) > len(first_word):
        print(second_word)
    else:
        print(first_word)
        print(second_word)


first_word, second_word = input().split()
print_longest(first_word, second_word)