from repositories import AccountRepository
from services import BankService

def main():
    db_path = 'bank.db'
    repo = AccountRepository(db_path)
    repo.create_table()
    service = BankService(repo)

    while True:
        print('\n--- MINI BANK ----')
        print('1. Hisob ochish')
        print('2. Pul o`tkazish')
        print('3. Balansni ko`rish')
        print('4. Chiqish')

        choice = input('Tanlang: ')

        try:
            if choice == '1':
                name = input('Ism: ')
                amount = float(input('Dastlabki summa: '))
                acc = service.register(name, amount)
                print(f"Hisob ochildi! ID: {acc.id}")

            elif choice == '2':
                from_id = int(input('Kimdan (ID): '))
                to_id = int(input('Kimga (ID): '))
                amount = float(input('Summa: '))
                service.transfer_money(from_id, to_id, amount)
                print("✅ O'tkazma bajarildi! SMS kutilmoqda...")

            elif choice == '3':
                uid = int(input('ID: '))
                acc = repo.get_by_id(uid)
                if acc:
                    print(f"💰{acc.name}: ${acc.balance}")
                else:
                    print("❌ Topilmadi")

            elif choice == '4':
                print('Xayr!')
                break
        except Exception as e:
            print(f"⚠️ Xatolik: {e}")

if __name__ == "__main__":
    main()