from database import create_tables, get_all_workers, get_max_salary
from validation import add_worker

create_tables()

def main():
    while True:
        print("\n--- İşçilər cədvəli ---")
        print("1. İşçi əlavə et")
        print("2. Siyahı")
        print("3. Ən yüksək maaş")
        print("0. Çıxış")

        choice = input("Seçim: ")

        if choice == "1":
            ad = input("Ad: ")
            maas = input("Maaş: ")
            if add_worker(ad, maas):
                print("Qeydiyyat uğurludur!")
            else:
                print("Qeydiyyat alınmadı!")

        elif choice == "2":
            workers = get_all_workers()
            if not workers:
                print("Siyahı boşdur.")
            else:
                print("\n--- İşçi Siyahısı ---")
                for w in workers:
                    print(f"ID: {w[0]} | Ad: {w[1]} | Maaş: {w[2]}")

        elif choice == "3":
            max_worker = get_max_salary()
            if max_worker:
                print(f"\nƏn yüksək maaş alan: {max_worker[0]} - {max_worker[1]} AZN")
            else:
                print("Məlumat tapılmadı.")

        elif choice == "0":
            break
        else:
            print("Yanlış seçim.")

if __name__ == "__main__":
    main()