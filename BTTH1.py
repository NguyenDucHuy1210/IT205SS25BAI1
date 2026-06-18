class BankAccount:
    # Class attributes
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.__account_number = account_number
        self.__balance = 0
        # Call setter to validate and format the name dynamically
        self.account_name = account_name

    # Getter for balance (Read-only property)
    @property
    def balance(self):
        return self.__balance

    # Getter for account_name
    @property
    def account_name(self):
        return self.__account_name

    # Setter for account_name with data transformation and validation (Edge Case 3)
    @account_name.setter
    def account_name(self, new_name: str):
        if not new_name or not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        # Remove extra whitespace and convert to UPPERCASE
        self.__account_name = " ".join(new_name.split()).upper()

    # Static method to validate account number length and digits
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        return account_number.isdigit() and len(account_number) == 10

    # Class method to update the system-wide transaction fee
    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    # Instance method to deposit money (Edge Case 1)
    def deposit(self, amount: int):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    # Instance method to withdraw money (Edge Case 1 & 2)
    def withdraw(self, amount: int):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.balance:,} VND")
            return
        
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    # Instance method to display detailed account statistics
    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        try:
            choice = int(input("Chọn chức năng (1-6): ").strip())
        except ValueError:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")
            continue

        match choice:
            case 1:
                print("--- MỞ TÀI KHOẢN MỚI ---")
                while True:
                    acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                    if BankAccount.validate_account_number(acc_num):
                        break
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                
                acc_name = input("Nhập tên chủ tài khoản: ")
                current_account = BankAccount(acc_num, acc_name)
                
                # Check if account creation failed due to empty name verification
                if current_account.account_name is None:
                    current_account = None
                else:
                    print("Mở tài khoản thành công!")
                    print(f"Số tài khoản: {acc_num}")
                    print(f"Tên chủ tài khoản: {current_account.account_name}")

            case 2:
                # Edge Case 4: Object existence check before operations
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                current_account.display_info()

            case 3:
                # Edge Case 4: Object existence check before operations
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                
                try:
                    tx_choice = int(input("Chọn loại giao dịch (1-2): ").strip())
                    amount = int(input("Nhập số tiền giao dịch: ").strip())
                    match tx_choice:
                        case 1:
                            current_account.deposit(amount)
                        case 2:
                            current_account.withdraw(amount)
                        case _:
                            print("Lựa chọn loại giao dịch không hợp lệ.")
                except ValueError:
                    print("Vui lòng nhập số tiền hợp lệ (kiểu số nguyên).")

            case 4:
                # Edge Case 4: Object existence check before operations
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                old_name = current_account.account_name
                new_name = input("Nhập tên mới: ")
                current_account.account_name = new_name
                
                # If setter block fails, name remains the same
                if current_account.account_name != old_name:
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

            case 5:
                print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: ").strip())
                    BankAccount.update_transaction_fee(new_fee)
                except ValueError:
                    print("Vui lòng nhập số phí hợp lệ.")

            case 6:
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")


if __name__ == "__main__":
    main()
