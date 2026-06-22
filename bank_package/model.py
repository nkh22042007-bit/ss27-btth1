from abc import ABC, abstractmethod


# lớp cha
class BaseAccount(ABC):
    # class attribute

    bank_name = "Vietcombank"

    def __init__(self, account_number: str, account_name: str):
        self.account_number = self.validate_account_number(account_number)
        self.account_name = self.validate_account_name(account_name)
        self.__balance = 0

    # getter lấy dữ liệu
    @property
    def balance(self) -> float:
        return self.__balance

    # tạo phương thưc để cộng và trừ tiền vì biên balance là private nên thằng con k dc kê thừa
    def _increase_balance(self, amount: float):
        self.__balance += amount

    def _decrease_balance(self, amount: float):
        self.__balance -= amount

    # abtract method

    @abstractmethod
    def deposit(self, amount: float):
        pass

    @abstractmethod
    def withdraw(self, amount: float):
        pass

    # nạp chồng toán tử

    def __add__(self, other):
        return self.__balance + other.__balance

    def __lt__(self, other):
        return self.__balance < other.__balance

    # static method
    @staticmethod
    def format_string(string: str) -> str:
        return string.strip().replace("  ", " ")

    @staticmethod
    def validate_account_number(account_number: str) -> str:
        format_account_number = account_number.strip().replace(" ", "")

        if not isinstance(format_account_number, str):
            raise TypeError("Kiểu dữ liệu không hợp lệ!")

        if len(format_account_number) != 10:
            raise ValueError("Số tài khoản phải là 10 số!")

        if not format_account_number.isdigit():
            raise ValueError("Số tài khoản phải là kiểu chữ số!")

        return format_account_number

    @staticmethod
    def validate_account_name(account_name: str) -> str:

        if not isinstance(account_name, str):
            raise TypeError("Tên tài khoản bắt buộc phải là kiểu chuỗi (str)!")

        clean_name = BaseAccount.format_string(account_name)

        check_special_word = clean_name.replace(" ", "")

        if not check_special_word.isalpha():
            raise TypeError("Tên không được chứa kĩ tự đặc biệt!")

        return clean_name.title()

    @staticmethod
    def validate_number(amount: float) -> float:

        if not isinstance(amount, (int, float)):
            raise TypeError("Kiểu dữ liệu phải là số!")

        if amount <= 0:
            raise ValueError("Giá trị phải lớn hơn 0!")

        return amount

    # class method

    @classmethod
    def update_bank_name(cls, new_name: str):

        if not isinstance(new_name, str):
            raise TypeError("Tên tài khoản bắt buộc phải là kiểu chuỗi (str)!")

        clean_name = BaseAccount.format_string(new_name)

        check_special_word = clean_name.replace(" ", "")

        if not check_special_word.isalpha():
            print("Sai kiểu dữ liệu!")
            return

        cls.bank_name = clean_name.title()


# lớp con sub SavingAccounts định nghĩa từ lớp cha
class SavingsAccount(BaseAccount):

    def __init__(self, account_number, account_name, interest_rate: float):
        super().__init__(account_number, account_name)

        self.interest_rate = self.validate_interest_rate(interest_rate)

    # method overRiding

    def deposit(self, amount):
        # phương thưc cộng tiền
        amount = self.validate_number(amount)

        # cộng tiền sau khi qua 2 luồng xác thực
        self._increase_balance(amount)
        print(f"Nạp thành công số tiền: {amount:,} VND")

    def withdraw(self, amount):

        # xác thực
        amount = self.validate_number(amount)

        # trừ tiền (phạt 2% tổng số tiền rút trc hạn)
        total_decrease = amount + (amount * 0.02)

        if total_decrease > self.balance:
            print("Số tiền rút ra không được quá số dư!")
            return

        self._decrease_balance(total_decrease)
        print(f"Phí phạt {self.interest_rate * 100} %: {amount * 0.02}")
        print(f"Rút thành công số tiền: {amount:,} VND")

    # static method
    @staticmethod
    def validate_interest_rate(interest_rate: float) -> float:

        if not isinstance(interest_rate, (int, float)):
            raise TypeError("Kiểu dữ liệu phải là số ")

        if interest_rate < 0:
            raise ValueError("Phần trăm lãi phải lớn hơn 0")

        return interest_rate

    # instance method
    def apply_interest(self):
        total_interest_money = self.balance * self.interest_rate

        self._increase_balance(total_interest_money)


# 2.3. Subclass 2: CreditAccount (Hạn mức tín dụng)
class CreditAccount(BaseAccount):

    def __init__(self, account_number, account_name, credit_limit: float):
        super().__init__(account_number, account_name)

        self.credit_limit = self.validate_credit_limit(credit_limit)

    # method overRiding

    def deposit(self, amount):
        # phương thưc cộng tiền
        amount = self.validate_number(amount)

        # cộng tiền sau khi qua 2 luồng xác thực
        self._increase_balance(amount)
        print(f"Nạp thành công số tiền: {amount:,} VND")

    def withdraw(self, amount):

        # xác thực
        amount = self.validate_number(amount)

        if not ((self.balance - amount) >= -self.credit_limit):
            print("Số tiền rút ra không được quá hạn mức!")
            return

        self._decrease_balance(amount)
        print(f"Rút thành công số tiền: {amount:,} VND")

    # static method
    @staticmethod
    def validate_credit_limit(credit_limit: float) -> float:

        if not isinstance(credit_limit, (int, float)):
            raise TypeError("Kiểu dữ liệu không hợp lệ!")

        if credit_limit < 0:
            print("Giá trị không được bé hơn 0")
            return
        return credit_limit


# =========================================================================
# 2.4. MIXIN CLASS: DigitalPremiumMixin (BỔ TRỢ DỊCH VỤ SỐ CAO CẤP)
# =========================================================================
class DigitalPremiumMixin:
    """Lớp độc lập cung cấp tính năng tiện ích số.

    Quy định: Không kế thừa từ BaseAccount và KHÔNG viết hàm __init__ 
    để tránh làm phá vỡ luồng siêu kế thừa super() của các lớp con sau này.
    """

    def cashback_reward(self, amount: float) -> float:
        """Hoàn tiền đúng 1% cho các giao dịch trực tuyến lớn hơn 5,000,000 VND."""
        # Chốt chặn 1: Bẫy kiểu dữ liệu số tiền đầu vào (Guard Clause)
        if not isinstance(amount, (int, float)):
            raise TypeError("Số tiền giao dịch trực tuyến phải là kiểu số!")

        # Chốt chặn 2: Nếu giao dịch nhỏ hơn hoặc bằng 5 triệu -> Không được hoàn tiền
        if amount <= 5000000:
            print(
                "[Dịch vụ số]: Giao dịch chưa đạt mốc tối thiểu 5,000,000 VND để nhận hoàn tiền.")
            return 0.0

        # Tính tiền hoàn trả (1% tương đương nhân với 0.01)
        cashback_money = amount * 0.01
        print(
            f"🎁 [Dịch vụ số]: Giao dịch trực tuyến hợp lệ! Bạn được hoàn lại 1%: +{cashback_money:,} VND.")
        return float(cashback_money)


# =========================================================================
# 2.5. MULTIPLE INHERITANCE SUBCLASS: HybridAccount (ĐA KẾ THỪA & MRO)
# =========================================================================
class HybridAccount(DigitalPremiumMixin, SavingsAccount):
    """Tài khoản thế hệ mới, đa năng, kế thừa từ cả SavingsAccount và DigitalPremiumMixin.

    Tích hợp toàn bộ khả năng sinh lãi (apply_interest) và hoàn tiền (cashback_reward).
    """

    def __init__(self, account_number: str, account_name: str, interest_rate: float):
        """Khởi tạo tài khoản Hybrid tuân thủ đúng quy tắc MRO."""
        # Gọi super() để kích hoạt chuỗi khởi tạo tuần tự của các lớp cha
        super().__init__(account_number, account_name, interest_rate)

    def deposit(self, amount):

        super().deposit(amount)

        cashback = self.cashback_reward(amount)

        if cashback > 0:
            self._increase_balance(cashback)
            print(f"💰 Số dư mới sau khi nhận ưu đãi: {self.balance:,.0f} VND")


print(HybridAccount.__mro__)


class VNPayGateway:
    """Cổng thanh toán độc lập VNPay."""
    def execute_pay(self, account, amount: float) -> bool:
        print(f"\n[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        
        if account.balance < amount and account.__class__.__name__ != "CreditAccount":
            print("❌ [VNPay]: Số dư tài khoản không đủ để thanh toán!")
            return False
            
        # Sử dụng đa hình để trừ tiền (Bất kể tài khoản gì)
        account.withdraw(amount)
        return True


class ViettelMoneyGateway:
    """Cổng thanh toán độc lập Viettel Money."""
    def execute_pay(self, account, amount: float) -> bool:
        print(f"\n[Hệ thống Viettel Money]: Đang khởi tạo giao dịch cho tài khoản {account.account_number}...")
        
        if account.balance < amount and account.__class__.__name__ != "CreditAccount":
            print("❌ [Viettel Money]: Thanh toán thất bại do tài khoản không đủ tiền!")
            return False
            
        account.withdraw(amount)
        return True