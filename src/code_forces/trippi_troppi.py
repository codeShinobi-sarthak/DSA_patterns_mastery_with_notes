def trippi_troppi(s: str) -> str:
    chars = [s[0]]
    for i in range(len(s)):
        if s[i] == " ":
            chars.append(s[i + 1])
        if len(chars) == 3:
            break
    return "".join(chars)


if __name__ == "__main__":
    # You can test the function here
    s = "hello world from codeforces"
    print(trippi_troppi(s))
