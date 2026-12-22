def is_pass(score, line=60):
    if score>=line:
        return "pass"
    else:return "not pass"
t=is_pass(61,62)
print(f"{t}")
