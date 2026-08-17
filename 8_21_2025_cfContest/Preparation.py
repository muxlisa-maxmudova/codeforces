# Day - 1 (writing codes from memory from scratch)
#
t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    base_length = 1

    for i in range(n-1):
        if s[i] != s[i+1]:
            base_length+=1
    final = base_length
    for i in range(1,n-1):
        current_links = (s[i] != s[i-1]) + (s[i] != s[i+1])
        after_deletion = s[i-1] != s[i+1]
        result = base_length - current_links + after_deletion
        final = min(result, final)
    print(final)































# 4 3 1 2 => 4 = n - i => 3 = 4 - 1; l = 1, 2

# 6
# 5 1 2 3 6 4 =>
# 6 3 2 1 5 4
# 3 2 1 4