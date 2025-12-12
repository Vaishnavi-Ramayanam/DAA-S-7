def custom_sort(words, order):
    order_map = {c: i for i, c in enumerate(order)}

    def compare(word):
        return [order_map[c] for c in word]

    words.sort(key=compare)
    return words

words = ["word", "world", "row"]
order = "worldabcefghijkmnpqstuvxyz"

result = custom_sort(words, order)
print(result)
