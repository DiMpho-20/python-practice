def duplicate_remover(my_list):
    result =[]
    for item in my_list:
        if item not in result:
            result.append(item)
    return result

print(duplicate_remover([1, 2, 2, 3, 4, 4, 5]))