from datetime import date

from src.employee_management.models import AttendanceStatus, LeaveStatus
from src.employee_management.system import EmployeeManagementSystem


def test_employee_lifecycle_and_reporting() -> None:
    ems = EmployeeManagementSystem()
    ems.add_department("ENG", "Engineering")

    employee = ems.add_employee(
        employee_id="E001",
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com",
        designation="Developer",
        department_id="ENG",
        base_salary=60000,
        date_of_joining=date(2024, 1, 1),
    )

    assert employee.full_name == "John Doe"
    assert ems.department_summary() == {"ENG": 1}

    ems.update_employee("E001", designation="Senior Developer")
    assert ems.get_employee("E001").designation == "Senior Developer"


def test_attendance_leave_and_payroll() -> None:
    ems = EmployeeManagementSystem()
    ems.add_department("HR", "Human Resources")
    ems.add_employee(
        employee_id="E010",
        first_name="Lia",
        last_name="Kim",
        email="lia.kim@example.com",
        designation="HR Executive",
        department_id="HR",
        base_salary=50000,
        date_of_joining=date(2023, 3, 15),
    )

    ems.log_attendance("E010", date(2025, 1, 2), AttendanceStatus.PRESENT)
    ems.log_attendance("E010", date(2025, 1, 3), AttendanceStatus.HALF_DAY)
    ems.log_attendance("E010", date(2025, 1, 6), AttendanceStatus.WORK_FROM_HOME)

    summary = ems.attendance_summary("E010", 2025, 1)
    assert summary[AttendanceStatus.PRESENT] == 1
    assert summary[AttendanceStatus.HALF_DAY] == 1
    assert summary[AttendanceStatus.WORK_FROM_HOME] == 1

    leave = ems.request_leave("E010", date(2025, 1, 20), date(2025, 1, 22), "Personal")
    reviewed = ems.review_leave(leave.leave_id, approve=True)
    assert reviewed.status == LeaveStatus.APPROVED
    assert ems.get_employee("E010").leave_balance == 21

    payroll = ems.process_monthly_payroll("E010", 2025, 1, allowances=1000, deductions=200)
    assert payroll.paid_days == 2.5
    assert payroll.net_salary > 0
