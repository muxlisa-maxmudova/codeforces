

# n = int(input())
# a = input().strip()
# badness = 0
# for i in range(n-1):
#     if a[i] != a[i+1]:
#         badness+=1
# min_len = badness
# for i in range(1, n-2):
#     old_changes = (a[i]!=a[i-1]) + (a[i]!=a[i+1]) + (a[i+1] != a[i+2])
#     after = a[i-1]!=a[i+2]
#     current_len = badness - old_changes + after
#     min_len= min(min_len, current_len)
# print(min_len)

# t = int(input())
# for _ in range(t):
#     n = int(input())
#     line = input()
#     max_line = 0
#     result=0
#     for i in range(n):
#         if line[i] == "#":
#             result+=1
#             max_line=max(max_line,result)
#         if line[i] == "*":
#             result=0
#
#     print(max_line//2+1 if max_line%2 else max_line//2)

# t = int(input())
# for _ in range(t):
#     n = int(input())
#     l = list(map(int, input().split()))
#     collector = 0
#     failure = False
#     for i in range(n):
#         if l[i]>i+1:
#             collector+=l[i]-(i+1)
#         if l[i]<i+1:
#             if (i+1)-l[i] <= collector:
#                 collector-=(i+1)-l[i]
#             else:
#                 failure = True
#                 break
#     print("NO" if failure else "YES")

# t = int(input())
# for _ in range(t):
#     n = int(input())
#     towers = list(map(int, input().split()))
#     k = (max(towers)+1)-min(towers)
#     print(k)

# t = int(input())
# for _ in range(t):
#     n, k = map(int, input().split())
#     arr = list(map(int, input()))
#     for i in range(n-k):
#         if arr[i] == 1:
#             arr[i]=0
#             arr[i+k] = 1 - arr[i+k]
#     if sum(arr) == 0:
#         print("YES")
#     else:
#         print("NO")

# t = int(input())
# for _ in range(t):
#     n, m = map(int, input().split())
#     s = []
#     f = set()
#     fault = False
#     for _ in range(n + m):
#         word = input()
#         s.append(word)
#     for i in range(n):
#         f.add((s[i][0]).upper())
#     for char in s[n:]:
#         for j in char:
#             if j not in f:
#                 fault=True
#                 break
#     if fault:
#         print("NO")
#     else:
#         print("YES")

# t = int(input())
# for _ in range(t):
#     n = int(input())
#     arr = (list(map(int, input().split())))
#     max_Indx = [0] * n
#     for i in range(1,n):
#         if arr[i]>=arr[max_Indx[i-1]]:
#             max_Indx[i] = i
#         else:
#             max_Indx[i] = max_Indx[i - 1]
#     L = n-1
#     operations = 0
#     while L>=0:
#         target_indx = max_Indx[L]
#         L = target_indx
#         operations += 1
#     print(operations)




#
#
# t = int(input())
# for _ in range(t):
#     n = int(input())
#     line = input()
#     base_length = 1
#     for i in range(n-1):
#         if line[i] != line[i+1]:
#             base_length+=1
#     new_length=base_length
#     for i in range(1,n-1):
#         current_length = (line[i] != line[i+1]) + (line[i] != line[i-1])
#         after = line[i-1] != line[i+1]
#         result = base_length - current_length + after
#         if result < new_length:
#             new_length=result
#     print(new_length)




t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    freq = [0 for k in range(1001)]
    for i in a:
        freq[i]+=1
    most_freq = freq.index(max(freq))
    sum_others = 0
    for i in a:
        if i != most_freq:
            sum_others+=i
    print(sum_others+most_freq*min(max(freq), sum(freq)-max(freq)+2))













