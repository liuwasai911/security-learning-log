def count_words(text):
    d = {}
    for w in text.split():
        d[w] = d.get(w,0) + 1
    return d
def top3(m):
    return sorted(m.items(), key=lambda x: x[1], reverse=True)[:3]

print(count_words("apple banana apple banana orange apple"))
print(top3(count_words("apple banana apple banana orange apple")))

                                        