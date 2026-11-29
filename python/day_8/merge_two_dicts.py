def merge_sum(a,b):
    output = {}
    for key,value in a.items():
        output[key] = value + output.get(key, 0)
    for key, value in b.items():
        output[key] = value + output.get(key, 0)
    return output

a = {"apple": 3, "banana": 2}
b = {"banana": 5, "cherry": 1}

assert merge_sum(a, b) == {"apple": 3, "banana": 7, "cherry": 1}
assert a == {"apple": 3, "banana": 2}     # unchanged
assert b == {"banana": 5, "cherry": 1}    # unchanged

assert merge_sum({}, {"x": 1}) == {"x": 1}
assert merge_sum({"x": 1}, {}) == {"x": 1}
assert merge_sum({}, {}) == {}
assert merge_sum({"x": 1.5}, {"x": 2.5}) == {"x": 4.0}

print("All tests passed!")