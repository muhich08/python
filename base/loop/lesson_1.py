# while

i = 0
while i < 5: # 6 = 2
    print("python")
    i = i + 2
    # = 4 + 2

i = 1
n = 100
while i <= n:
    if i % 2 == 1:
        print(i)
    i = i + 1

i = 1
n = 30
while i <= n:
    if i % 3 == 0 and i % 5 == 0:
        print(i)
    i = i + 1

i = 1
n = 5
s = 0

while i <= n: # 1 <= 5
    s = s + 1 # 10 + 5
    i = i + 1
print(s)