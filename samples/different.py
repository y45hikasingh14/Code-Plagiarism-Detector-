def is_palindrome(text):
    cleaned = text.lower()
    return cleaned == cleaned[::-1]


words = ["level", "python", "madam"]
for w in words:
    if is_palindrome(w):
        print(w, "is a palindrome")
    else:
        print(w, "is not a palindrome")