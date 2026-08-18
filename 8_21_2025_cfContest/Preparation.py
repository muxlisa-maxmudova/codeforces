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

# t = int(input())
# for _ in range(t):
#     num = int(input())
#     d = len(str(num))
#     print(10**d+1)

#2236 - Tatar TV show

# t = int(input())
# for _ in range(t):
#     n,k = map(int, input().split())
#     binary = list(map(int, input()))
#     for i in range(n-k):
#         if binary[i] == 1:
#             binary[i] = 0
#             binary[i+k] = 1 - binary[i+k]
#     if sum(binary) == 0:
#         print("YES")
#     else:
#         print("NO")

#Day - 2 Prefix max index

# temp = [12, 15, 10, 18, 14, 22, 19]
#
# max_update = [0] * len(temp)
# max_update[0] = temp[0]
# for i in range(1, len(temp)):
#     if temp[i] > max_update[i-1]: # mistake fixed
#         max_update[i] = temp[i]
#     else:
#         max_update[i] = max_update[i-1]
# print(max_update)

# Suffix max index
prices = [7, 1, 5, 3, 6, 4]
max_update = [0] * len(prices) # [0 0 0 0 0 4]
max_update[len(prices)-1] = prices[len(prices)-1]
for i in range(len(prices)-2, -1, -1):
    max_update[i] = max(max_update[i+1], prices[i])
print(max_update)

#[7, 6, 6, 6, 6, 4]





































