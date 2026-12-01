# codeforces


def string_shuffle(s: str, t: str, queries: list[list[int]], n: int) -> bool:
    for query in queries:
        L, R = query

        temp_s = list(s)  # strings are immutable in Python, so work on a list of chars

        for i in range(n):
            if temp_s[i] == t[i]:
                continue

            new_l = i + L
            new_r = i + R

            # swapped = False

            for j in range(new_l, new_r + 1):
                if temp_s[j] == t[i]:
                    pass
                    # ? swap here
                    # temp_s[i], temp_s[j] = temp_s[j], temp_s[i]
                    # swapped = True

            # if not swapped: return False

    return True


if __name__ == "__main__":
    print(string_shuffle("abcdef", "acbdef", [[1, 3], [2, 4]], 6))
