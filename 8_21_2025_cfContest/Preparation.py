n = int(input())
a = list(map(int,input().split()))
freq = [0 for i in range(n+2)]
for i in a:
    freq[i] += 1
mex = 0
for i in range(n + 2):
    if freq[i] == 0:
        mex = i
        break
print(freq, mex)

for i in a:
    if i >= mex:
        print(mex, end = ' ')
    elif freq[i] == 1:
        print(i, end = ' ')
    else:
        print(mex, end = ' ')
