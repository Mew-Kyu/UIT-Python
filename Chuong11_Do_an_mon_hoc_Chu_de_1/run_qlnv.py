#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
QLNV Database Connection Test Tool
Kiểm tra kết nối database trước khi chạy ứng dụng chính
"""

import sys
import os
import importlib.util

def test_database_connection():
    """Test database connection and provide setup guidance"""
    print("=" * 60)
    print("           KIỂM TRA KẾT NỐI DATABASE")
    print("=" * 60)

    # Check if pyodbc is installed
    try:
        import pyodbc
        print("✓ pyodbc đã được cài đặt")
    except ImportError:
        print("✗ pyodbc chưa được cài đặt")
        print("  Chạy lệnh: pip install pyodbc")
        return False

    # Try to import and test MSSQLServer module
    try:
        # Import from the specific MSSQLServer.py file
        spec = importlib.util.spec_from_file_location("db_module", os.path.join(os.path.dirname(__file__), "MSSQLServer.py"))
        db_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(db_module)

        print("✓ Module MSSQLServer đã được import")

        # Test database connection
        print("\nĐang kiểm tra kết nối SQL Server...")
        if db_module.test_connection():
            print("✓ Kết nối SQL Server thành công!")

            # Test database initialization
            print("\nĐang kiểm tra database QLNV_DB...")
            db_module.init_db()
            print("✓ Database QLNV_DB đã sẵn sàng!")

            return True
        else:
            print("✗ Không thể kết nối SQL Server")
            return False

    except Exception as e:
        print(f"✗ Lỗi: {e}")
        print("\nHướng dẫn khắc phục:")
        print("1. Đảm bảo SQL Server đang chạy")
        print("2. Chạy script: qlnv_database_setup.sql trong SQL Server Management Studio")
        print("3. Kiểm tra cấu hình kết nối trong MSSQLServer.py")
        return False

def run_main_app():
    """Run the main QLNV application"""
    try:
        # Import and run the main app
        spec = importlib.util.spec_from_file_location("QLNV_APP", os.path.join(os.path.dirname(__file__), "QLNV_APP.py"))
        app_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app_module)

        app_module.main()

    except Exception as e:
        print(f"Lỗi khi chạy ứng dụng: {e}")

def main():
    """Main entry point"""
    print("Công cụ kiểm tra và khởi chạy ứng dụng QLNV")
    print("Phiên bản: MSSQL Server Edition")
    print("-" * 60)

    # Test database connection first
    if test_database_connection():
        print("\n" + "=" * 60)
        print("           HỆ THỐNG ĐÃ SẴN SÀNG")
        print("=" * 60)

        choice = input("\nBạn có muốn khởi chạy ứng dụng QLNV không? (y/n): ").strip().lower()
        if choice in ['y', 'yes', '']:
            print("\nĐang khởi chạy ứng dụng QLNV...")
            run_main_app()
        else:
            print("Cảm ơn bạn đã sử dụng!")
    else:
        print("\n" + "=" * 60)
        print("           CẦN THIẾT LẬP HỆ THỐNG")
        print("=" * 60)
        print("\nVui lòng thực hiện các bước sau:")
        print("1. Cài đặt pyodbc: pip install pyodbc")
        print("2. Đảm bảo SQL Server đang chạy")
        print("3. Chạy script qlnv_database_setup.sql")
        print("4. Chạy lại công cụ này để kiểm tra")

        input("\nNhấn Enter để thoát...")

if __name__ == "__main__":
    main()
