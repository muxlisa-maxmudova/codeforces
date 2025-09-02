def main():
    t = int(input())
    for _ in range(t):
        a, b = map(int, input().split())
        b -= a
        l, r = 2, 1000000000
        while l < r:
            m = (l + r) // 2
            if m * (m - 1) // 2 <= b:
                l = m+1
            else:
                r = m
        print(l-1)
main()
