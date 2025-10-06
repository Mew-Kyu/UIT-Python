# Controller Layer - MVC Pattern for MSSQL Server
from typing import Dict, List, Optional
import sys
import os
import importlib.util

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import from the specific MSSQLServer.py file, not the directory
spec = importlib.util.spec_from_file_location("db_module", os.path.join(os.path.dirname(__file__), "MSSQLServer.py"))
db_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db_module)

from QLNV_Luong import (
    calculate_salaries, calculate_year_end_bonuses,
    get_employee_list, format_employee_table
)

class QLNVController:
    def __init__(self):
        self.current_user: Optional[Dict] = None
        self.is_admin_connected = False
        self.user_connections = 0
        self.max_user_connections = 2

    def initialize_system(self):
        """Initialize database and system"""
        db_module.init_db()

    def login(self, username: str, password: str) -> tuple[bool, str]:
        """Handle user login"""
        user = db_module.authenticate_user(username, password)

        if not user:
            return False, "Tên đăng nhập hoặc mật khẩu không đúng!"

        if user['role'] == 'admin':
            if self.is_admin_connected:
                return False, "Admin đã được kết nối từ phiên khác!"
            self.is_admin_connected = True
            self.current_user = user
            return True, f"Đăng nhập thành công với quyền Admin!"

        elif user['role'] == 'user':
            if self.user_connections >= self.max_user_connections:
                return False, f"Đã đạt giới hạn {self.max_user_connections} kết nối User!"
            self.user_connections += 1
            self.current_user = user
            return True, f"Đăng nhập thành công với quyền User! (Kết nối {self.user_connections}/{self.max_user_connections})"

        return False, "Loại tài khoản không hợp lệ!"

    def logout(self):
        """Handle user logout"""
        if self.current_user:
            if self.current_user['role'] == 'admin':
                self.is_admin_connected = False
            elif self.current_user['role'] == 'user':
                self.user_connections = max(0, self.user_connections - 1)
            self.current_user = None

    def is_logged_in(self) -> bool:
        """Check if user is logged in"""
        return self.current_user is not None

    def is_admin(self) -> bool:
        """Check if current user is admin"""
        return self.current_user and self.current_user['role'] == 'admin'

    def get_current_user_info(self) -> str:
        """Get current user information"""
        if not self.current_user:
            return "Chưa đăng nhập"
        return f"{self.current_user['username']} ({self.current_user['role']})"

    def get_employee_list_formatted(self) -> str:
        """Get formatted employee list"""
        employees = get_employee_list()
        return format_employee_table(employees)

    def calculate_all_salaries(self) -> tuple[bool, str]:
        """Calculate salaries for all employees"""
        if not self.is_admin():
            return False, "Chỉ Admin mới có quyền tính lương!"

        try:
            employees = calculate_salaries()
            result = f"Đã tính lương cho {len(employees)} nhân viên.\n\n"
            result += format_employee_table(employees)
            return True, result
        except Exception as e:
            return False, f"Lỗi khi tính lương: {str(e)}"

    def process_year_end_bonuses(self) -> tuple[bool, str]:
        """Process year-end bonuses"""
        if not self.is_admin():
            return False, "Chỉ Admin mới có quyền xét thưởng!"

        try:
            employees = calculate_year_end_bonuses()
            result = f"Đã xét thưởng cuối năm cho {len(employees)} nhân viên.\n\n"
            result += format_employee_table(employees)
            return True, result
        except Exception as e:
            return False, f"Lỗi khi xét thưởng: {str(e)}"

    def get_connection_status(self) -> str:
        """Get current connection status"""
        status = []
        status.append(f"Admin kết nối: {'Có' if self.is_admin_connected else 'Không'}")
        status.append(f"User kết nối: {self.user_connections}/{self.max_user_connections}")

        # Test database connection
        try:
            if db_module.test_connection():
                status.append("Database: Kết nối thành công")
            else:
                status.append("Database: Lỗi kết nối")
        except:
            status.append("Database: Lỗi kết nối")

        return "\n".join(status)

__all__ = ['QLNVController']
