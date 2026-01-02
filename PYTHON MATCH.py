# PYTHON MATCH STATEMENT 
# Konsep dasar penggunaan match statement di Python
# match = versi modern dari if–elif–else yang lebih rapi dan lebih readable.
# Cocok buat kondisi berbasis nilai tetap (hari, menu, status, kode).


# Contoh Dasar Match
day = 4

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")


# 🧠 Cara kerja:
    # day dicek sekali
    # Dicocokkan ke setiap case
    # Ketemu → eksekusi → stop


# Default Case (_)
day = 10

match day:
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Hari tidak valid")


# 📌 _ = fallback
# 📌 HARUS DI PALING BAWAH



# Combine Value (|)
day = 4

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")


# 📌 | = or versi match



# Match + Guard (if di case)
month = 5
day = 4

match day:
    case 1 | 2 | 3 | 4 | 5 if month == 5:
        print("Weekday di bulan Mei")
    case _:
        print("No match")


# 📌 Dipakai kalau perlu kondisi tambahan