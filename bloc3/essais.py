for i in range(1, 4):
    print("tour", i)

total = 0
for i in range(1, 4):
    total = total + i
    print("tour", i, "total", total)

    n = 1
while n <= 8:
    n = n + 1
print("n à la sortie :", n)

for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)


while True:
        m=input("mot:")
        if m =="stop":
         break
    
