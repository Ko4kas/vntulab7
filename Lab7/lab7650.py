def count_words(sentence):
    # Підрахунок входжень кожного слова у словнику
    counts = {}
    for word in sentence.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


sentence = input()
print(count_words(sentence))