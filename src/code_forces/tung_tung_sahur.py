import sys


def check_sound(p: str, s: str) -> bool:
    i = 0
    j = 0

    while i < len(p) and j < len(s):
        curr_hit = p[i]
        if s[j] != curr_hit:
            return False
        j += 1

        if j < len(s) and s[j] == curr_hit:
            j += 1

        i += 1

    return i == len(p) and j == len(s)


def main():
    # Reading all tokens at once is the fast way to take input in Python
    data = sys.stdin.read().split()
    t = int(data[0])

    for i in range(t):
        p = data[2 * i + 1]
        s = data[2 * i + 2]

        print("YES" if check_sound(p, s) else "NO")


if __name__ == "__main__":
    main()
