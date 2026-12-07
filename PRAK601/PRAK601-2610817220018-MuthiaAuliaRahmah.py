baris, kolom = map(int, input().split())

data = input().split()

for i in range(baris):
    print(" ".join(data[i * kolom:(i + 1) * kolom]))