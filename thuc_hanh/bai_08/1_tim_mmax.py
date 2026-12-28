n = int (input())
x = int (input())
max = min = x
for i in range(n-1):
    x = int(input())
    if(x> max):
        max = x
    if ( x< min):
        min = x
print(max)
print(min)