#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
QLNV Command Line Interface Application
Quản lý nhân viên với MSSQL Server database theo mô hình MVC
"""

import sys
import os
import importlib.util

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import from the specific files using importlib to avoid conflicts
spec = importlib.util.spec_from_file_location("QLNV_MVC", os.path.join(os.path.dirname(__file__), "QLNV_MVC.py"))
mvc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mvc_module)

class QLNVApp:
    def __init__(self):
        self.controller = mvc_module.QLNVController()
        self.running = True

    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        """Print application header"""
        print("=" * 60)
        print("           HỆ THỐNG QUẢN LÝ NHÂN VIÊN")
        print("           (MSSQL Server Database)")
        print("=" * 60)
        user_info = self.controller.get_current_user_info()
        print(f"Người dùng hiện tại: {user_info}")
        print("-" * 60)

    def print_menu(self):
        """Print main menu"""
        print("-" * 21 + " QLNV " + "-" * 21)

        if not self.controller.is_logged_in():
            print("1. Đăng nhập")
            print("0. Thoát")
        else:
            print("1. Admin kết nối")
            print("2. User 2 kết nối")
            print("3. Lấy danh sách nhân viên")
            if self.controller.is_admin():
                print("4. Tính lương, hiển thị ds_nv đã tính lương")
                print("5. Xét thưởng cuối năm")
            print("8. Xem trạng thái kết nối")
            print("9. Đăng xuất")
            print("0. Thoát")

        print("-" * 48)

    def handle_login(self):
        """Handle user login"""
        print("\n=== ĐĂNG NHẬP ===")
        username = input("Tên đăng nhập: ").strip()
        password = input("Mật khẩu: ").strip()

        if username and password:
            success, message = self.controller.login(username, password)
            print(f"\n{message}")
            if success:
                input("\nNhấn Enter để tiếp tục...")
        else:
            print("Vui lòng nhập đầy đủ thông tin!")
            input("\nNhấn Enter để tiếp tục...")

    def handle_menu_choice(self, choice: str):
        """Handle menu choice"""
        if not self.controller.is_logged_in():
            if choice == '1':
                self.handle_login()
            elif choice == '0':
                print("\nCảm ơn bạn đã sử dụng hệ thống!")
                self.running = False
            else:
                print("\nVui lòng đăng nhập trước!")
                input("Nhấn Enter để tiếp tục...")
            return

        # Handle choices when logged in
        if choice == '1':
            print("\n=== ADMIN KẾT NỐI ===")
            if self.controller.is_admin():
                print("Bạn đã đăng nhập với quyền Admin!")
                print("Bạn có toàn quyền truy cập vào hệ thống.")
            else:
                print("Bạn không có quyền Admin!")
                print("Chỉ có thể xem danh sách nhân viên và trạng thái kết nối.")
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '2':
            print("\n=== USER KẾT NỐI ===")
            print(f"Người dùng hiện tại: {self.controller.get_current_user_info()}")
            print("\nTrạng thái kết nối:")
            print(self.controller.get_connection_status())
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '3':
            print("\n=== DANH SÁCH NHÂN VIÊN ===")
            try:
                employee_list = self.controller.get_employee_list_formatted()
                print(employee_list)
            except Exception as e:
                print(f"Lỗi khi lấy danh sách nhân viên: {e}")
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '4':
            print("\n=== TÍNH LƯƠNG NHÂN VIÊN ===")
            success, result = self.controller.calculate_all_salaries()
            print(result)
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '5':
            print("\n=== XÉT THƯỞNG CUỐI NĂM ===")
            success, result = self.controller.process_year_end_bonuses()
            print(result)
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '8':
            print("\n=== TRẠNG THÁI KẾT NỐI ===")
            print("Thông tin kết nối hệ thống:")
            print(self.controller.get_connection_status())
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '9':
            print("\n=== ĐĂNG XUẤT ===")
            self.controller.logout()
            print("Đã đăng xuất thành công!")
            input("\nNhấn Enter để tiếp tục...")

        elif choice == '0':
            print("\nCảm ơn bạn đã sử dụng hệ thống!")
            self.running = False

        else:
            print("\nLựa chọn không hợp lệ!")
            input("Nhấn Enter để tiếp tục...")

    def run(self):
        """Main application loop"""
        # Initialize system
        print("Đang khởi tạo hệ thống MSSQL Server...")
        try:
            self.controller.initialize_system()
            print("Khởi tạo thành công!")
        except Exception as e:
            print(f"Lỗi khởi tạo: {e}")
            print("Vui lòng:")
            print("1. Đảm bảo SQL Server đang chạy")
            print("2. Chạy script qlnv_database_setup.sql trước")
            print("3. Cài đặt pyodbc: pip install pyodbc")
            input("Nhấn Enter để thoát...")
            return

        while self.running:
            self.clear_screen()
            self.print_header()
            self.print_menu()

            choice = input("Chọn chức năng: ").strip()
            self.handle_menu_choice(choice)

def main():
    """Main entry point"""
    try:
        app = QLNVApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\nChương trình bị dừng bởi người dùng.")
    except Exception as e:
        print(f"\nLỗi hệ thống: {e}")
        print("Vui lòng kiểm tra:")
        print("1. SQL Server đang chạy")
        print("2. Database QLNV_DB đã được tạo")
        print("3. pyodbc đã được cài đặt")
        input("Nhấn Enter để thoát...")

if __name__ == "__main__":
    print("Khởi động ứng dụng QLNV với MSSQL Server...")
    print("=" * 60)
    print("Yêu cầu hệ thống:")
    print("1. SQL Server đang chạy")
    print("2. Đã chạy script: qlnv_database_setup.sql")
    print("3. Đã cài đặt: pip install pyodbc")
    print("=" * 60)
    print("Tài khoản demo:")
    print("- Admin: username=admin, password=admin123")
    print("- User1: username=user1, password=user123")
    print("- User2: username=user2, password=user456")
    print("-" * 60)
    main()
