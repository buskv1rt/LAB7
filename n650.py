def count_words(sentence):
    words = sentence.split()
    result = {}
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result
sentence = input()
print(count_words(sentence))