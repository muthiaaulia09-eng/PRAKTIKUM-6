n = int(input())

input()
A = []
for i in range(n):
    A.append(list(map(int, input().split())))

input()
B = []
for i in range(n):
    B.append(list(map(int, input().split())))

print("Matriks AXB")
for i in range(n):
    baris = []
    for j in range(n):
        total = 0
        for k in range(n):
            total += A[i][k] * B[k][j]
        baris.append(str(total))
    print(" ".join(baris))