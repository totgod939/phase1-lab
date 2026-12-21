def is_valid(s):
    pairs = {")":"(","]":"[","}":"{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        else:
            if not stack or stack[-1]!=pairs[ch]:
                return False
            stack.pop()
    return not stack

print(is_valid("()[]{}"))   # True
print(is_valid("(]"))      
