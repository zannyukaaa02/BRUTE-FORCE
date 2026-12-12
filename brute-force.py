import itertools
import time

# Password simulasi
target_password = "123456"

digits = "0123456789"

print("=" * 40)
print("       PYTHON BRUTE FORCE DEMO")
print("=" * 40)

start_time = time.time()
total_attempt = 0
found = False

for length in range(1, 7):

    print(f"\nMencoba kombinasi {length} digit...")

    for combination in itertools.product(digits, repeat=length):

        password = "".join(combination)
        total_attempt += 1

        # Pengecekan lokal
        if password == target_password:

            end_time = time.time()

            print("\n[+] PASSWORD DITEMUKAN!")
            print(f"[+] Password : {password}")
            print(f"[+] Percobaan: {total_attempt}")
            print(f"[+] Waktu    : {end_time - start_time:.4f} detik")

            found = True
            break

    if found:
        break

if not found:
    print("Password tidak ditemukan.")
