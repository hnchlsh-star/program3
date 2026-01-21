secret_number = 999

print("Selamat datang di game tebak angka!")
print("Angka rahasia adalah antara 1 sampai 1000. Coba tebak!")

while True:
    try:
        guess_number = int(input("Masukkan angka tebakan Anda: "))
        if guess_number == secret_number:
            print("Selamat! Tebakan Anda benar.")
            break
        elif guess_number < secret_number:
            print("Terlalu kecil. Coba lagi!")
        else:
            print("Terlalu besar. Coba lagi!")
    except ValueError:
        print("Input tidak valid. Masukkan angka bulat.")