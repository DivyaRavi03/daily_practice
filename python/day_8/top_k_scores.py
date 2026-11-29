def top_k(items, k, field = "score"):
    output = []
    if k <= 0:
        return []
    else:
        for i in range(len(items)):
            if field not in items[i]:
                continue
            output.append(items[i])
        output = sorted(output, key=lambda i:i[field], reverse = True)
    return output[:k]

docs = [
    {"id": "a", "score": 0.72},
    {"id": "b", "score": 0.91},
    {"id": "c"},                      # no score
    {"id": "d", "score": 0.85},
    {"id": "e", "score": 0.91},
    {"id": "f", "score": 0.40},
]

assert [d["id"] for d in top_k(docs, 3)] == ["b", "e", "d"]
assert [d["id"] for d in top_k(docs, 10)] == ["b", "e", "d", "a", "f"]
assert top_k(docs, 0) == []
assert top_k([], 3) == []

people = [{"name": "Asha", "age": 30}, {"name": "Ben", "age": 25}]
assert top_k(people, 1, field="age") == [{"name": "Asha", "age": 30}]

assert len(docs) == 6

print("All tests passed!")
    