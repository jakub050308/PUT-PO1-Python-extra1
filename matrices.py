# remove column with del val[0] in loop, row with list comprehension
import copy

N = int(input())

A = []
B = []

for i in range(N):
    A.append(list(input().split()))
for i in range(N-1):
    B.append(list(input().split()))
#count = 0

for j in range(N):
    for i in range(N):
        temp = copy.deepcopy(A)
        for el in temp:
            del el[i]
        temp = temp[:j] + temp[j+1:]
        #count+=1
        #print(temp)
        check = temp == B
        if check:
            break
    if check:
        break

print(check)
