# PYTHON FOR LOOP
# Konsep
# for = iterasi item demi item
# Dipakai buat list, tuple, set, dict, string.

# Contoh Dasar
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

# 📌 Ga perlu index manual
# 📌 Clean & aman


# Loop String
for huruf in "banana":
    print(huruf)

# Break di For
for fruit in fruits:
    if fruit == "banana":
        break  # Stop total
    print(fruit)

# Continue di For
for fruit in fruits:
    if fruit == "banana":
        continue  # Skip banana
    print(fruit)

range()
# 0 sampai 4
for x in range(5):
    print(x)

# 2 sampai 5
for x in range(2, 6):
    print(x)

# Loncat 3
for x in range(2, 30, 3):
    print(x)

# 📌 range itu 0-based
# 📌 angka terakhir tidak termasuk



# Else di For
for x in range(5):
    print(x)
else:
    print("Loop selesai")

# 📌 else ga jalan kalau kena break



# Nested Loop
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for a in adj:
    for f in fruits:
        print(a, f)


# 📌 Outer loop → inner loop jalan penuh
# 📌 Dipakai buat kombinasi data

# pass di Loop
for x in [1, 2, 3]:
    pass  # Placeholder, biar ga error


# 📌 Dipakai saat:
    # Struktur belum jadi
    # Logic nanti nyusul