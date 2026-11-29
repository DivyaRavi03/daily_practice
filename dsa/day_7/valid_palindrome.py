def is_palindrome(string):
    cleaned = ""
    for c in string:
        if c.isalnum():
            cleaned+=c.lower()
    for i in range(len(cleaned)//2):
        if cleaned[i] != cleaned[(len(cleaned)-i)-1]:
            return False
    return True

tests = ["A man, a plan, a canal: Panama", "race a car", " ", "0P", "ab_a"]
for t in tests:
    print(repr(t), is_palindrome(t))