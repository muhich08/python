# break, continue, else

s = 0

while True:
    namber = int(input("Ведите одно число: "))
    if namber == 0:
        break
    elif namber > 10:
        continue 
    s = s + namber

print(s)

word = "java"

i = 0
while i < len(word):
    if word[i] == "a":
        break
    i = i + 1
else:
    print("буквы а в строке нет")
