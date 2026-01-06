class bankaccount:
    def __init__(self):
        self._balance = 0
    
    def deposite(self, amount):
        if amount >0:
            self._balance += amount
            print(f'ฝากสำเร็จ: {amount} บาท')
        else:
            print('ยอดเงินฝากมากกว่า 0')

    def withdraw(self, amount):
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            print(f'ถอนเงินสำเร็จ: {amount} บาท')
        else:
            print(f'ถอนเงินไม่สำเร็จ (ยอดเงินไม่เพียงพอต่อการถอน) {amount}')
        def check_balance(self):
            return self._balance
         