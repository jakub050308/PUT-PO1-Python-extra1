# remove column with del val[0] in loop, row with list comprehension

N = int(input())

A = []
B = []

for i in range(N):
    A.append(list(input().split()))
for i in range(N-1):
    B.append(list(input().split()))

print(N)
print(A)
print(B)
