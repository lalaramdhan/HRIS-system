from __future__ import annotations

import calendar
from datetime import date
from uuid import uuid4

from .models import (
    AttendanceRecord,
    AttendanceStatus,
    DataStore,
    Department,
    Employee,
    LeaveRequest,
    LeaveStatus,
    PayrollRecord,
)


class EmployeeManagementSystem:
    """A comprehensive in-memory employee management system."""

    def __init__(self) -> None:
        self.store = DataStore()

    # Department management
    def add_department(self, department_id: str, name: str, manager_employee_id: str | None = None) -> Department:
        if department_id in self.store.departments:
            raise ValueError(f"Department {department_id} already exists")

        department = Department(
            department_id=department_id,
            name=name,
            manager_employee_id=manager_employee_id,
        )
        self.store.departments[department_id] = department
        return department

    # Employee management
    def add_employee(
        self,
        employee_id: str,
        first_name: str,
        last_name: str,
        email: str,
        designation: str,
        department_id: str,
        base_salary: float,
        date_of_joining: date,
    ) -> Employee:
        if employee_id in self.store.employees:
            raise ValueError(f"Employee {employee_id} already exists")
        if department_id not in self.store.departments:
            raise ValueError(f"Department {department_id} does not exist")

        employee = Employee(
            employee_id=employee_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            designation=designation,
            department_id=department_id,
            base_salary=base_salary,
            date_of_joining=date_of_joining,
        )
        self.store.employees[employee_id] = employee
        return employee

    def update_employee(self, employee_id: str, **updates: object) -> Employee:
        employee = self._get_employee(employee_id)
        for field, value in updates.items():
            if not hasattr(employee, field):
                raise ValueError(f"Unknown employee field: {field}")
            setattr(employee, field, value)
        return employee

    def deactivate_employee(self, employee_id: str) -> Employee:
        employee = self._get_employee(employee_id)
        employee.is_active = False
        return employee

    def get_employee(self, employee_id: str) -> Employee:
        return self._get_employee(employee_id)

    def list_active_employees(self) -> list[Employee]:
        return [employee for employee in self.store.employees.values() if employee.is_active]

    # Attendance management
    def log_attendance(self, employee_id: str, work_date: date, status: AttendanceStatus) -> AttendanceRecord:
        self._get_employee(employee_id)
        duplicate = next(
            (
                record
                for record in self.store.attendance
                if record.employee_id == employee_id and record.work_date == work_date
            ),
            None,
        )
        if duplicate:
            raise ValueError("Attendance already logged for employee on this date")

        record = AttendanceRecord(employee_id=employee_id, work_date=work_date, status=status)
        self.store.attendance.append(record)
        return record

    # Leave management
    def request_leave(self, employee_id: str, start_date: date, end_date: date, reason: str) -> LeaveRequest:
        employee = self._get_employee(employee_id)
        if end_date < start_date:
            raise ValueError("end_date cannot be before start_date")

        leave_request = LeaveRequest(
            leave_id=str(uuid4()),
            employee_id=employee_id,
            start_date=start_date,
            end_date=end_date,
            reason=reason,
        )
        if leave_request.duration_days > employee.leave_balance:
            raise ValueError("Insufficient leave balance")

        self.store.leave_requests[leave_request.leave_id] = leave_request
        return leave_request

    def review_leave(self, leave_id: str, approve: bool) -> LeaveRequest:
        leave_request = self.store.leave_requests.get(leave_id)
        if not leave_request:
            raise ValueError(f"Leave request {leave_id} not found")
        if leave_request.status != LeaveStatus.PENDING:
            raise ValueError("Leave request has already been reviewed")

        leave_request.status = LeaveStatus.APPROVED if approve else LeaveStatus.REJECTED
        if approve:
            employee = self._get_employee(leave_request.employee_id)
            employee.leave_balance -= leave_request.duration_days
        return leave_request

    # Payroll management
    def process_monthly_payroll(
        self,
        employee_id: str,
        year: int,
        month: int,
        allowances: float = 0.0,
        deductions: float = 0.0,
    ) -> PayrollRecord:
        employee = self._get_employee(employee_id)
        _, total_days = calendar.monthrange(year, month)
        working_days = len([day for day in range(1, total_days + 1) if date(year, month, day).weekday() < 5])

        attendance_records = [
            record
            for record in self.store.attendance
            if record.employee_id == employee_id and record.work_date.year == year and record.work_date.month == month
        ]

        paid_days = 0.0
        for record in attendance_records:
            if record.status in (AttendanceStatus.PRESENT, AttendanceStatus.WORK_FROM_HOME):
                paid_days += 1
            elif record.status == AttendanceStatus.HALF_DAY:
                paid_days += 0.5

        payroll_record = PayrollRecord(
            employee_id=employee_id,
            year=year,
            month=month,
            working_days=working_days,
            paid_days=min(paid_days, float(working_days)),
            base_salary=employee.base_salary,
            allowances=allowances,
            deductions=deductions,
        )
        self.store.payroll.append(payroll_record)
        return payroll_record

    # Reporting
    def department_summary(self) -> dict[str, int]:
        summary: dict[str, int] = {department_id: 0 for department_id in self.store.departments}
        for employee in self.store.employees.values():
            if employee.is_active:
                summary[employee.department_id] += 1
        return summary

    def attendance_summary(self, employee_id: str, year: int, month: int) -> dict[AttendanceStatus, int]:
        self._get_employee(employee_id)
        summary: dict[AttendanceStatus, int] = {status: 0 for status in AttendanceStatus}
        for record in self.store.attendance:
            if record.employee_id == employee_id and record.work_date.year == year and record.work_date.month == month:
                summary[record.status] += 1
        return summary

    def _get_employee(self, employee_id: str) -> Employee:
        employee = self.store.employees.get(employee_id)
        if not employee:
            raise ValueError(f"Employee {employee_id} does not exist")
        return employee
