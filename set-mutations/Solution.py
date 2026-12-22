# Enter your code here. Read input from STDIN. Print output to STDOUT
a = int(input())
aset = set(map(int, input().split()))
oset = int(input())
for _ in range(oset):
    x = list(input().split())
    xs = set(map(int, input().split()))
    if(x[0]=='intersection_update'):
        aset.intersection_update(xs)
    elif(x[0]=='update'):
        aset.update(xs)
    elif(x[0]=='symmetric_difference_update'):
        aset.symmetric_difference_update(xs)
    else:
        aset.difference_update(xs)
print(sum(aset))
