a = int(input())
b = int(input())

x = a if a > b else b
while not (x % a == 0 and x % b == 0):
    x += 1

print(x)
