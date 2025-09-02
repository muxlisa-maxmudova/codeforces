
l, r = map(int, input().split())


def ask(sm):
    if (sm * (sm - 1)) // 2 <= r:
        return 1
    else:
        return 0


def main():
    global r, l
    while r > l:
        mid = (l + r) // 2
        if ask(mid):
            l = mid+1
        else:
            r = mid
    print(l-1)
main()

