import string

def tokenize(text):
    cleaned = ""
    for char in text:
        if char not in string.punctuation:
            cleaned += char.lower()
    return cleaned.split()

def vocab_size(tokens):
    words = set(tokens)
    return len(words)

assert tokenize("Hello, world! Hello again.") == ["hello", "world", "hello", "again"]
assert vocab_size(tokenize("Hello, world! Hello again.")) == 3

assert tokenize("Don't STOP.") == ["dont", "stop"]
assert tokenize("  spaces\tand\nnewlines  ") == ["spaces", "and", "newlines"]
assert tokenize("state-of-the-art") == ["stateoftheart"]
assert tokenize("...!!!") == []
assert tokenize("") == []
assert vocab_size([]) == 0

print("All tests passed!")