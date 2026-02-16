x = int(input("enter a num:"))
y = int(input("enter a num:"))
z = int(input("enter a num:"))
n = int(input("enter how many num u want:"))

result = [
    [i, j, k]
    for i in range(x + 1)
    for j in range(y + 1)
    for k in range(z + 1)
    if i + j + k != n
]

print(result)
