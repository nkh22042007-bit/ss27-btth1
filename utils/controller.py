# module xử lí chức năng điều khiển luồng chương trình

from bank_package.model import BaseAccount, SavingsAccount, CreditAccount, HybridAccount, VNPayGateway, ViettelMoneyGateway

# chức năng mở tài khoản mới


def handle_open_account(accounts: list):

    print("\n--- MỞ TÀI KHOẢN NGÂN HÀNG MỚI ---")

    print("\nChọn loại tài khoản muốn mở:")
    print("a. Tài khoản Tiết kiệm (Savings Account - Lãi suất 5%/năm)")
    print("b. Tài khoản Tín dụng (Credit Account - Hạn mức 20 triệu VND)")
    print("c. Tài khoản Siêu cấp Đa năng (Hybrid Account - Tích hợp hoàn tiền)")

    sub_choice = input("Nhập lựa chọn của bạn (a/b/c): ").strip().lower()

    match sub_choice:
        case "a":
            # tài khoản tiết kiệm
            # nhập số tk
            account_number = input(
                "Nhập số tài khoản mới (10 chữ số): ").strip()

            if not account_number:
                print("k được để trống!")
                return None

            try:
                BaseAccount.validate_account_number(account_number)
            except (TypeError, ValueError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # nhập tên tk:
            account_name = input("Nhập vào tên tài khoản: ").strip()
            if not account_name:
                print("k được để trống!")
                return None
            try:
                BaseAccount.validate_account_name(account_name)
            except (ValueError, TypeError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # nhập số lãi
            interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
            try:
                BaseAccount.validate_number(interest_rate)
            except (ValueError, TypeError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # được r thì tạo tài khoản
            new_account = SavingsAccount(
                account_number, account_name, interest_rate)

        case "b":
            # tài khoản hạn mức (credit account)
            # nhập số tk
            account_number = input(
                "Nhập số tài khoản mới (10 chữ số): ").strip()

            if not account_number:
                print("k được để trống!")
                return None

            try:
                BaseAccount.validate_account_number(account_number)
            except (TypeError, ValueError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # nhập tên tk:
            account_name = input("Nhập vào tên tài khoản: ").strip()
            if not account_name:
                print("k được để trống!")
                return None
            try:
                BaseAccount.validate_account_name(account_name)
            except (ValueError, TypeError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # nhập số lãi
            credit_limit = float(input("Nhập vào giới hạn hạn mức tín dụng: "))
            try:
                BaseAccount.validate_number(credit_limit)
            except (ValueError, TypeError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # được r thì tạo tài khoản
            new_account = CreditAccount(
                account_number, account_name, credit_limit)

        case "c":
            # tài khoản Đa năng Hybrid
            # nhập số tk
            account_number = input(
                "Nhập số tài khoản mới (10 chữ số): ").strip()

            if not account_number:
                print("k được để trống!")
                return None

            try:
                BaseAccount.validate_account_number(account_number)
            except (TypeError, ValueError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # nhập tên tk:
            account_name = input("Nhập vào tên tài khoản: ").strip()
            if not account_name:
                print("k được để trống!")
                return None
            try:
                BaseAccount.validate_account_name(account_name)
            except (ValueError, TypeError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # nhập số lãi
            interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
            try:
                BaseAccount.validate_number(interest_rate)
            except (ValueError, TypeError) as error:
                print(f"❌ Thất bại: {error}")
                return None

            # được r thì tạo tài khoản
            new_account = HybridAccount(
                account_number, account_name, interest_rate)
        case _:
            print("lỰA CHỌN KHÔNG HỢP LỆ!")
            return None

    accounts.append(new_account)

    return new_account


# *** Chức năng 2: Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)

def handle_show_mro(accounts: list, current_account):

    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")

    print("--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")

    print(f"Loại tài khoản: {current_account.__class__.__name__}")
    print(f"Ngân hàng: {current_account.bank_name}")
    print(f"Số tài khoản: {current_account.account_number}")
    print(f"Chủ tài khoản: {current_account.account_name.upper()}")
    print(f"Số dư: {current_account.balance:,} VND")

    # đối tượng có tỉ số lãi suất
    if hasattr(current_account, "interest_rate"):
        print(f"Lãi suất:: {current_account.interest_rate:,} % / năm")

    # Nếu đối tượng có thuộc tính 'credit_limit' (CreditAccount)
    if hasattr(current_account, "credit_limit"):
        print(f"Hạn mức tín dụng: {current_account.credit_limit:,} VND")

    print("\n--- THỨ TỰ KẾ THỪA (MRO) CỦA ĐỐI TƯỢNG ---")
    for index, cls in enumerate(current_account.__class__.__mro__, start=1):
        print(f"  {index}. {cls.__name__}")


# Chức năng 3: Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)

def handle_transactions(current_account):

    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    sub_choice = input("Chọn giao dịch (1-2): ").strip()

    if sub_choice not in ["1", "2"]:
        print("❌ Lỗi: Lựa chọn giao dịch không hợp lệ!")
        return

    amount = float(input("Nhập số tiền cần xử lí: "))

    try:
        BaseAccount.validate_number(amount)
    except (TypeError, ValueError) as error:
        print("X lỗi: ", error)

    match sub_choice:
        case "1":
            # tính đa hình nạp tình
            current_account.deposit(amount)
        case "2":
            # tính đa hình rút tiền
            current_account.withdraw(amount)
            print(f"Số dư còn lại: {current_account.balance:,} VND")
        case _:
            print("Lựa chọn không hợp lệ!")


#  *** Chức năng 4: Tích lũy / Áp dụng lãi suất định kỳ

def handle_apply_interest(current_account):

    if current_account is None:
        print("Vui lòng chọn tính năng 1 trước!")
        return

    if current_account.balance == 0:
        print("Tài khoản hiện tại có 0 đồng chưa tính được tiền lãi!")
        return

    if not hasattr(current_account, "interest_rate"):
        print("tính năng không hỗ trợ.")
        return

    # có thì tính toán
    print("--- TÍNH LÃI ĐỊNH KỲ ---")
    # số tiền nhận được
    interest_money = current_account.balance * current_account.interest_rate

    print(f"Số dư trước tính lãi: {current_account.balance}")
    print(f"Lãi suất năm: {current_account.interest_rate * 100:,} %")
    print(f"Tiền lãi nhận được: {interest_money:,}VND")

    current_account.deposit(interest_money)

    print(f"Số dư mới sau khi cộng lãi: {current_account.balance}")


# *** Chức năng 5: Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)

def handle_operator_overloading(accounts, current_account):

    if len(accounts) < 2:
        print("Phải có từ 2 tài khoản trở lên mới so sánh được!")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
    print(
        f"Tài khoản (A): {accounts[0].account_name} (Số dư: {accounts[0].balance:,} VND)")
    print(
        f"Tài khoản đối ứng (B): {accounts[1].account_name} (Số dư: {accounts[1].balance:,} VND)")

    # ĐÃ SỬA: Gọi đúng chuẩn Operator Overloading bằng ký tự toán học tự nhiên
    if accounts[0] < accounts[1]:
        print("[Kết quả so sánh (<)]: Số dư tài khoản A NHỎ HƠN số dư tài khoản B.")
    else:
        print(
            "[Kết quả so sánh (<)]: Số dư tài khoản A LỚN HƠN HOẶC BẰNG số dư tài khoản B.")

    total_revenue = accounts[0] + accounts[1]
    print(
        f"[Kết quả Tổng hợp (+)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total_revenue:,} VND.")

# HÀM TOÀN CỤC ĐỘC LẬP MINH CHỨNG DUCK TYPING (CHỨC NĂNG 6)
# =========================================================================


def process_payment(payment_gateway, account, amount: float):
    """Hàm độc lập, không quan tâm gateway thuộc class nào, 
    miễn là class đó có hàm 'execute_pay'.
    """
    # Duck Typing: Cứ gọi hàm execute_pay, Python tự động trích xuất đúng class đang chạy
    success = payment_gateway.execute_pay(account, amount)

    if success:
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,} VND.")
        print(f"Số dư mới: {account.balance:,} VND.")


# --- CHỨC NĂNG 6: THANH TOÁN QUA CỔNG TRUNG GIAN (DUCK TYPING) ---
def handle_duck_typing(current_account):
    if current_account is None:
        print("❌ Hệ thống chưa ghi nhận tài khoản active. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
    print("1. Thanh toán qua VNPay")
    print("2. Thanh toán qua Viettel Money")
    gateway_choice = input("Chọn cổng thanh toán (1-2): ").strip()

    if gateway_choice not in ["1", "2"]:
        print("❌ Lỗi: Lựa chọn cổng thanh toán không hợp lệ!")
        return

    raw_bill = input("Nhập số tiền hóa đơn: ").strip().replace(",", "")
    try:
        bill_amount = float(raw_bill)
        BaseAccount.validate_number(bill_amount)
    except (TypeError, ValueError) as error:
        print("❌ Số tiền hóa đơn không hợp lệ: ", error)
        return

    # Xác định Object của cổng thanh toán tương ứng dựa trên lựa chọn
    gateway = VNPayGateway() if gateway_choice == "1" else ViettelMoneyGateway()

    # Kích hoạt Duck Typing thông qua hàm toàn cục độc lập
    try:
        process_payment(gateway, current_account, bill_amount)
    except (TypeError, ValueError) as error:
        print(f"❌ Thanh toán thất bại: {error}")