t=int(input())
for _ in range(t):
    a, b = map(int, input().split())
    def main():
        l, r = 2, 1e9
        while l<r:
            mid = (l+r)//2
            if mid*(mid-1)//2+a <= b:
                l = mid+1
            else:
                r=mid
        print(int(l-1))

    main()
