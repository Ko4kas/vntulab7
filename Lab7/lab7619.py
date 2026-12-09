def is_vowel(letter):
    # Літера голосна, якщо вона є серед голосних англійської абетки
    return letter.lower() in "aeiou"


letter = input()
print(is_vowel(letter))