# Business Logic for Employee Management (Model Layer)
from typing import Dict, List
import sys
import os
import importlib.util

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import from the specific MSSQLServer.py file
spec = importlib.util.spec_from_file_location("db_module", os.path.join(os.path.dirname(__file__), "MSSQLServer.py"))
db_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db_module)

def calculate_salaries() -> List[Dict]:
    """Calculate salaries for all employees based on their type"""
    employees = db_module.fetch_all_employees()

    for emp in employees:
        loai = emp['loai']
        luong_cb = emp['luong_cb']

        if loai == 'vp':  # Van phong
            so_ng = emp['so_ng'] or 0
            luong_ht = luong_cb + so_ng * 180_000
        elif loai == 'bh':  # Ban hang
            so_sp = emp['so_sp'] or 0
            luong_ht = luong_cb + so_sp * 15_000
        elif loai == 'ql':  # Quan ly
            he_so = emp['he_so_ql'] or 1.0
            luong_ht = int(luong_cb * he_so)
        else:
            luong_ht = luong_cb

        db_module.update_employee_salary(emp['id'], luong_ht)

    return db_module.fetch_all_employees()

def calculate_year_end_bonuses() -> List[Dict]:
    """Calculate year-end bonuses for all employees"""
    employees = db_module.fetch_all_employees()

    for emp in employees:
        loai = emp['loai']
        bonus = 0

        if loai == 'vp':  # Van phong
            so_ng = emp['so_ng'] or 0
            if so_ng >= 22:
                bonus = 1_000_000
        elif loai == 'bh':  # Ban hang
            so_sp = emp['so_sp'] or 0
            if so_sp >= 240:
                bonus = (so_sp - 200) * 2_000
        elif loai == 'ql':  # Quan ly
            luong_ht = emp['luong_ht'] or 0
            if luong_ht > 0:
                bonus = int(luong_ht * 0.2)  # 20% of current salary

        db_module.update_employee_bonus(emp['id'], bonus)

    return db_module.fetch_all_employees()

def reset_bonuses():
    """Reset all employee bonuses to 0"""
    db_module.reset_all_bonuses()

def get_employee_list() -> List[Dict]:
    """Get current employee list"""
    return db_module.fetch_all_employees()

def format_employee_table(employees: List[Dict]) -> str:
    """Format employee data as a table"""
    if not employees:
        return "Không có nhân viên nào trong hệ thống."

    # Header
    header = f"{'ID':<5} {'Họ tên':<20} {'Loại':<4} {'Lương CB':>12} {'Số ngày':>8} {'Số SP':>7} {'Hệ số QL':>9} {'Lương HT':>12} {'Thưởng':>12}"
    separator = "-" * len(header)

    lines = [header, separator]

    for emp in employees:
        so_ng_str = str(emp['so_ng']) if emp['so_ng'] is not None else ""
        so_sp_str = str(emp['so_sp']) if emp['so_sp'] is not None else ""
        he_so_str = str(emp['he_so_ql']) if emp['he_so_ql'] is not None else ""

        line = f"{emp['id']:<5} {emp['ho_ten']:<20} {emp['loai']:<4} {emp['luong_cb']:>12,} {so_ng_str:>8} {so_sp_str:>7} {he_so_str:>9} {emp['luong_ht']:>12,} {emp['thuong']:>12,}"
        lines.append(line)

    return "\n".join(lines)

__all__ = [
    'calculate_salaries', 'calculate_year_end_bonuses', 'reset_bonuses',
    'get_employee_list', 'format_employee_table'
]
