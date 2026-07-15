def most_commont(my_list):
    counts={}
    for w in my_list:
        if w in counts:
            counts[w] += 1
        else:
            counts[w] =1

    mode=max(counts, key=counts.get)
    return mode

print(most_commont([1, 3, 2, 1, 4, 1, 3, 2, 1]))
print(most_commont(["cat", "dog", "cat", "bird", "dog", "cat"]))