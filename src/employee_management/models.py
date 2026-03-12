from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class AttendanceStatus(str, Enum):
    PRESENT = "present"
    ABSENT = "absent"
    HALF_DAY = "half_day"
    WORK_FROM_HOME = "work_from_home"


class LeaveStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


@dataclass(slots=True)
class Department:
    department_id: str
    name: str
    manager_employee_id: str | None = None


@dataclass(slots=True)
class Employee:
    employee_id: str
    first_name: str
    last_name: str
    email: str
    designation: str
    department_id: str
    base_salary: float
    date_of_joining: date
    leave_balance: int = 24
    is_active: bool = True

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()


@dataclass(slots=True)
class LeaveRequest:
    leave_id: str
    employee_id: str
    start_date: date
    end_date: date
    reason: str
    status: LeaveStatus = LeaveStatus.PENDING

    @property
    def duration_days(self) -> int:
        return (self.end_date - self.start_date).days + 1


@dataclass(slots=True)
class AttendanceRecord:
    employee_id: str
    work_date: date
    status: AttendanceStatus


@dataclass(slots=True)
class PayrollRecord:
    employee_id: str
    year: int
    month: int
    working_days: int
    paid_days: float
    base_salary: float
    allowances: float = 0.0
    deductions: float = 0.0

    @property
    def net_salary(self) -> float:
        gross = (self.base_salary / self.working_days) * self.paid_days
        return round(gross + self.allowances - self.deductions, 2)


@dataclass(slots=True)
class DataStore:
    employees: dict[str, Employee] = field(default_factory=dict)
    departments: dict[str, Department] = field(default_factory=dict)
    leave_requests: dict[str, LeaveRequest] = field(default_factory=dict)
    attendance: list[AttendanceRecord] = field(default_factory=list)
    payroll: list[PayrollRecord] = field(default_factory=list)
