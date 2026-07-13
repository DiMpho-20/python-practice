def find_word(word,sentence):
    counts={}
    for w in sentence.split():
        if w in counts:
            counts[w] += 1
        else:
            counts[w] =1

    return counts

print(find_word("hello", "hello world hello python world"))