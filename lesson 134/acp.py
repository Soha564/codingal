def check_sum_string(s, a, b, index):
    if index == len(s):
        return True

    total = str(int(a) + int(b))

    if not s.startswith(total, index):
        return False

    return check_sum_string(s, b, total, index + len(total))


def is_sum_string(s):
    n = len(s)

    for i in range(1, n):
        for j in range(i + 1, n):

            a = s[:i]
            b = s[i:j]

            if (len(a) > 1 and a[0] == '0') or \
               (len(b) > 1 and b[0] == '0'):
                continue

            if check_sum_string(s, a, b, j):
                return True

    return False


s = input("Enter a string: ")

if is_sum_string(s):
    print("It is a Sum String")
else:
    print("It is not a Sum String")