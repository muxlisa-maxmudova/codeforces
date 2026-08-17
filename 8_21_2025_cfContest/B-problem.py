
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(str, input().split()))
    left = []
    right = ""
    for i in range(n-1):
        if a[i] < a[i+1]:
            if len(left)==0 or a[i]>min(left):
                left.insert(len(left)-1,a[i])
            elif a[i]<min(left):
                left.insert(0,a[i])
        else:
                right+=a[i]
    print("".join(left)+right)
