# Enter your code here. Read input from STDIN. Print output to STDOUT
nset = set(map(int, input().split()))
n = int(input())
for _ in range(n):
    aset = set(map(int, input().split()))
    if not nset > aset :
        print("False")
        exit()
print("True")
