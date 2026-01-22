import time
import threading
from repositories import AccountRepository
from utils import timer

def send_sms_background(user_name, msg):
    time.sleep(2)
    print(f"\n📩 [SMS] {user_name} ga xabar ketdi: {msg}")

class BankService:
    def __init__(self, repo: AccountRepository):
        self.repo = repo
    
    @timer
    def register(self, name: str, initial_deposit: float):
        if initial_deposit < 0:
            raise ValueError("Boshlang'ich summa manfiy bo'lishi mumkin emas!")
        return self.repo.create_account(name, initial_deposit)
    
    @timer
    def transfer_money(self, from_id: int, to_id: int, amount:float):
        if amount <= 0:
            raise ValueError("O'tkazma summasi musbat bo'lishi kerak!")
        
        sender = self.repo.get_by_id(from_id)
        receiver = self.repo.get_by_id(to_id)

        if not sender:
            raise ValueError("Yuboruvchi topilmadi!")
        
        if not receiver:
            raise ValueError("Qabul qiluvchi topilmadi!")
        
        if sender.balance < amount:
            raise ValueError("Hisobda mablag' yetarli emas!")
        
        self.repo.transfer(from_id, to_id, amount)

        # Concurrency: SMS yuborish (Thread)
        t = threading.Thread(target=send_sms_background, args=(sender.name, f"-%{amount} yechildi"))
        t.start()