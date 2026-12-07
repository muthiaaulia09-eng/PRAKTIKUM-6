n = int(input())

data = list(map(int, input().split()))

hasil = []
for i in range(n):
    hasil.append(str(data[i] * (i + 1)))

print(" ".join(hasil))