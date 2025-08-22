# my_list = ['apple', 'banana', 'cherry']
# print(f"Original list: {my_list}")
# D = len(my_list)
# V = 0
# # Add 'orange' to the beginning of the list
# my_list.insert(D, 'orange')
# print(f"Updated list: {my_list}")
t = int(input())
def solve():
    n = int(input())
    final = list(map(str, input()))
    s = int(input())
    b = input()
    c = input()
    for i in range(len(c)):
        if c[i] == 'D':
            final.insert(len(final), b[i])
        else:
            final.insert(0, b[i])

    print(''.join(final))
for i in range(t):
    solve()

