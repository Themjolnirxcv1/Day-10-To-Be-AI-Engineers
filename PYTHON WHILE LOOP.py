# PYTHON WHILE LOOP
# Konsep

# while = ulangi selama kondisi True
# Kalau lupa update kondisi → infinite loop → laptop lu panas → lu nyalahin Python.

# Contoh Dasar
i = 1

while i < 6:
    print(i)
    i += 1  # Wajib biar ga infinite

# Break (Stop Paksa)
i = 1

while i < 6:
    print(i)
    if i == 3:
        break  # Keluar dari loop
    i += 1

# Continue (Skip Iterasi)
i = 0

while i < 6:
    i += 1
    if i == 3:
        continue  # Loncat, ga ngeprint
    print(i)

# Else di While
i = 1

while i < 6:
    print(i)
    i += 1
else:
    print("Loop selesai normal")


# 📌 else tidak jalan kalau ada break