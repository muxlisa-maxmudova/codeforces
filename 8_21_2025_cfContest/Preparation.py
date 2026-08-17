# Day - 1 (writing codes from memory from scratch)
# 2254B - Evanescent
# t = int(input())
# for _ in range(t):
#     n = int(input())
#     s = input()
#     base_length = 1
#
#     for i in range(n-1):
#         if s[i] != s[i+1]:
#             base_length+=1
#     final = base_length
#     for i in range(1,n-1):
#         current_links = (s[i] != s[i-1]) + (s[i] != s[i+1])
#         after_deletion = s[i-1] != s[i+1]
#         result = base_length - current_links + after_deletion
#         final = min(result, final)
#     print(final)

# 2244 - Nikita and Books

# t = int(input())
# for _ in range(t):
#     n = int(input())
#     arr = list(map(int, input().split()))
#     collector = 0
#     fault = False
#     for i in range(n):
#         if arr[i]>i+1 and i!=n-1:
#             collector += arr[i]-(i+1)
#         if arr[i]<=i+1:
#             if collector >= (i+1-arr[i]):
#                 collector-=i+1-arr[i]
#             else:
#                 fault=True
#                 break
#     if fault:
#         print("NO")
#     else:
#         print("YES")

# 2241B - Good times, Good times

t = int(input())
for _ in range(t):
    num = int(input())
    d = len(str(num))
    print(10**d+1)






































# 4 3 1 2 => 4 = n - i => 3 = 4 - 1; l = 1, 2

# 6
# 5 1 2 3 6 4 =>
# 6 3 2 1 5 4
# 3 2 1 4