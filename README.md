# Comprehensive Employee Management System

A modular Python-based Human Resource Information System (HRIS) for managing employees, departments, attendance, leave, and payroll in one place.

## Features

- **Department management**
  - Create and track organizational departments.
  - Generate department-wise active employee headcount.

- **Employee management**
  - Add, update, retrieve, and deactivate employees.
  - Maintain employee profile details, salary, and leave balance.

- **Attendance management**
  - Log daily attendance (present, absent, half-day, work-from-home).
  - Build monthly attendance summaries by employee.

- **Leave management**
  - Submit leave requests with date range and reason.
  - Approve/reject requests with leave-balance deduction on approval.

- **Payroll management**
  - Process monthly payroll using paid-day calculation from attendance.
  - Support allowances and deductions to produce net salary.

- **Reporting**
  - Department summary report.
  - Employee attendance summary report.

## Project Structure

```text
src/
  employee_management/
    __init__.py
    models.py
    system.py
    cli.py
tests/
  test_employee_management.py
```

## Quick Start

### 1. Run the sample CLI

```bash
python -m src.employee_management.cli
```

### 2. Run tests

```bash
pytest -q
```

## Core Design

- Uses **dataclasses** for domain models.
- Uses a central `EmployeeManagementSystem` service class.
- Keeps data in-memory for easy prototyping and extension.
- Business rules are encapsulated in methods (e.g., leave validation, payroll paid-day logic).

## Future Enhancements

- REST API layer (FastAPI/Flask).
- Persistent storage (PostgreSQL/MySQL).
- Role-based access control (HR, Admin, Manager).
- Web dashboard for HR operations.
- Export reports to CSV/PDF.
