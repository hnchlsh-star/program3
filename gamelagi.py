import random

# Daftar kata-kata sederhana yang mudah diketahui
words = ["apel", "mobil", "rumah", "kucing", "bunga", "meja", "kursi", "bola", "ikan", "burung"]

# Pilih kata rahasia secara acak
secret_word = random.choice(words)

# Acak huruf-huruf dari kata rahasia
shuffled_letters = ''.join(random.sample(secret_word, len(secret_word)))

print("Selamat datang di game menyusun kata!")
print(f"Susunlah huruf-huruf berikut menjadi kata yang benar: {shuffled_letters}")
print("Kata terdiri dari huruf-huruf tersebut.")

while True:
    guess = input("Masukkan kata yang Anda susun: ").lower().strip()
    if guess == secret_word:
        print("Selamat! Anda berhasil menyusun kata dengan benar.")
        break
    else:
        print("Jawaban salah. Coba lagi!")
