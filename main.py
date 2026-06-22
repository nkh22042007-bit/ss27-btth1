"""File điều hành chính giả lập hệ thống Vietcombank Digibank Pro Simulator."""
from bank_package.model import BaseAccount, SavingsAccount, CreditAccount, HybridAccount, VNPayGateway, ViettelMoneyGateway
import utils.controller as ctrl


def main():
    # Ban đầu, hệ thống khởi tạo biến danh sách quản lý tài khoản và tài khoản hiện tại
    accounts = [SavingsAccount("0123456789", "Lộc", 0.05),
                CreditAccount("0123456789", "Lộc", 0.05)]
    current_account = SavingsAccount("0123456789", "Lộc", 0.05)

    while True:
        # Giao diện hiển thị trạng thái tài khoản đang được chọn (Nếu có)
        print("\n==============================================")
        if current_account:
            print(f" 👤 ĐANG CHỌN: [{current_account.account_number}] - {current_account.account_name} "
                  f"({current_account.__class__.__name__})")
        else:
            print(" 👤 TRẠNG THÁI: Chưa chọn tài khoản mục tiêu")
        print("==============================================")

        print("===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
        print("1. Mở tài khoản mới (Chọn loại tài khoản)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
        print("4. Tích lũy / Áp dụng lãi suất định kỳ")
        print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
        print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")

        choice_str = input("Chọn chức năng (1-7): ").strip()

        # GUARD CLAUSE 1: Chặn bấm phím Enter trống
        if not choice_str:
            print("[Lỗi]: Vui lòng chọn một số chức năng cụ thể từ 1 đến 7!")
            continue

        # Khối try-except thu hẹp tối đa để tóm lỗi nhập chữ hoặc ký tự lạ
        try:
            user_choice = int(choice_str)
            is_valid_format = True
        except ValueError:
            is_valid_format = False

        # GUARD CLAUSE 2: Chặn định dạng ký tự sai
        if not is_valid_format:
            print("[Lỗi]: Định dạng sai! Vui lòng chỉ nhập số nguyên trong khoảng 1-7.")
            continue

        # ĐIỀU PHỐI CHỨC NĂNG BẰNG MATCH-CASE
        match user_choice:
            case 1:
                # Kích hoạt tính năng 1 và cập nhật tài khoản hiện tại vừa tạo
                # Hàm trả về đối tượng tài khoản mới để gán vào current_account
                new_acc = ctrl.handle_open_account(accounts)
                if new_acc:
                    current_account = new_acc

            case 2:
                # Chức năng 2: Xem thông tin & MRO
                ctrl.handle_show_mro(accounts, current_account)

            case 3:
                # Chức năng 3: Giao dịch Nạp/Rút & Đa hình
                ctrl.handle_transactions(current_account)
                pass

            case 4:
                # Chức năng 4: Tích lũy sinh lãi suất
                ctrl.handle_apply_interest(current_account)
                pass

            case 5:
                # Chức năng 5: Overloading (+, <)
                ctrl.handle_operator_overloading(accounts, current_account)
                pass

            case 6:
                # Chức năng 6: Cổng trung gian Duck Typing
                ctrl.handle_duck_typing(current_account)
                pass

            case 7:
                print(
                    "\nCảm ơn bạn đã sử dụng Vietcombank Digibank Pro. Phiên giao dịch kết thúc!")
                break

            case _:
                print(
                    "[Lỗi]: Lựa chọn nằm ngoài phạm vi! Vui lòng chọn số từ 1 đến 7.")


if __name__ == "__main__":
    main()
