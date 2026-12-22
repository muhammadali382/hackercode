# Enter your code here. Read input from STDIN. Print output to STDOUT
a,b = map(int,input().split())
ar = list(map(int,input().split()))
x = set(map(int,input().split()))
y = set(map(int,input().split()))
c = 0
for i in ar:
    if i in x:
        c = c+1
    elif i in y:
        c = c -1
print(c)
