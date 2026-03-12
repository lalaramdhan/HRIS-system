from __future__ import annotations

from datetime import date

from .models import AttendanceStatus
from .system import EmployeeManagementSystem


def build_sample_system() -> EmployeeManagementSystem:
    ems = EmployeeManagementSystem()
    ems.add_department("ENG", "Engineering")
    ems.add_department("HR", "Human Resources")

    ems.add_employee(
        employee_id="E001",
        first_name="Ava",
        last_name="Sharma",
        email="ava.sharma@company.com",
        designation="Software Engineer",
        department_id="ENG",
        base_salary=85000,
        date_of_joining=date(2022, 4, 4),
    )
    ems.log_attendance("E001", date.today(), AttendanceStatus.PRESENT)
    return ems


def main() -> None:
    ems = build_sample_system()
    employee = ems.get_employee("E001")
    print("Employee Management System initialized")
    print(f"Loaded employee: {employee.full_name} ({employee.designation})")
    print("Department headcount:", ems.department_summary())


if __name__ == "__main__":
    main()
