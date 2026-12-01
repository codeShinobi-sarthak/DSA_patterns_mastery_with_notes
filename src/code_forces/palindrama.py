# codeforces


def palindrama(s: str) -> int:
    length = len(s)
    if length == 1:
        return 0
    operations = 0

    for i in range(length // 2):
        start = ord(s[i])
        end = ord(s[length - i - 1])

        if start == end:
            operations += 1
            continue

        if abs(end - start) % 2 == 0:
            operations += 1

    return operations if operations == length // 2 else -1


if __name__ == "__main__":
    print(palindrama("ab"))
    print(palindrama("aabbcc"))
    print(palindrama("cadi"))
