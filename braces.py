def valid(s):
    while "()" in s or "{}" in s or "[]" in s:
        s = s.replace("()", "")
        s = s.replace("{}", "")
        s = s.replace("[]", "")

    return s == ""


s = input("Enter brackets: ")

print(valid(s))
