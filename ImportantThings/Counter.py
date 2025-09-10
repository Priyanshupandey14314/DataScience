from collections import Counter

data = ["apple", "banana", "apple", "orange", "banana", "apple"]
counts = Counter(data)

print(counts)        # Counter({'apple': 3, 'banana': 2, 'orange': 1})
print(counts.most_common(2))  # [('apple', 3), ('banana', 2)]
