def print_long_words(words, min_length):
    # Відбір слів, довжина яких перевищує min_length
    long_words = [word for word in words if len(word) > min_length]
    print(*long_words)


words = input().split()
min_length = int(input())
print_long_words(words, min_length)