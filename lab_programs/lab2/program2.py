from abc import ABC, abstractmethod
class Employee(ABC):
  employee_count = 0
  def __init__(self, employee_id, name):
    if not str(employee_id).strip():
      raise ValueError("Employee ID is required")
    if not name.strip():
      raise ValueError("Employee name is required")
    self.employee_id = str(employee_id)
    self.name = name
    Employee.employee_count += 1
  @staticmethod
  def is_positive(value):
    return isinstance(value, (int, float)) and value >= 0
  @classmethod
  def from_dict(cls, data):
    return cls(**data)
  @abstractmethod
  def calculate_salary(self):
    pass
  def payroll_slip(self):
    return (f"ID: {self.employee_id} | Name: {self.name} | "
        f"Net salary: Rs. {self.calculate_salary():.2f}")
class FullTimeEmployee(Employee):
  def __init__(self, employee_id, name, basic, hra, medical, pf):
    super().__init__(employee_id, name)
    values = [basic, hra, medical, pf]
    if not all(self.is_positive(v) for v in values):
      raise ValueError("Salary components cannot be negative")
    if pf > basic + hra + medical:
      raise ValueError("PF cannot exceed gross earnings")
    self.basic, self.hra = basic, hra
    self.medical, self.pf = medical, pf
  def calculate_salary(self):
    return self.basic + self.hra + self.medical - self.pf
class PartTimeEmployee(Employee):
  def __init__(self, employee_id, name, hours, hourly_rate):
    super().__init__(employee_id, name)
    if not self.is_positive(hours) or not self.is_positive(hourly_rate):
      raise ValueError("Hours and rate cannot be negative")
    self.hours, self.hourly_rate = hours, hourly_rate
  def calculate_salary(self):
    return self.hours * self.hourly_rate
class ContractEmployee(Employee):
  def __init__(self, employee_id, name, contract_amount, bonus):
    super().__init__(employee_id, name)
    if not self.is_positive(contract_amount) or not self.is_positive(bonus):
      raise ValueError("Contract amount and bonus cannot be negative")
    self.contract_amount, self.bonus = contract_amount, bonus
  def calculate_salary(self):
    return self.contract_amount + self.bonus
def process_payroll(employees):
  for employee in employees:
    print(employee.payroll_slip())
employees = [
  FullTimeEmployee("101", "vishnu", 30000, 5000, 2000, 1800),
  PartTimeEmployee("102", "vardhan", 80, 250),
  ContractEmployee("103", "chary", 40000, 3000)
]
process_payroll(employees)
print("Employees created:", Employee.employee_count)
# Alternative constructor
record = {"employee_id": "104", "name": "Nisha",
     "hours": 60, "hourly_rate": 300}
part_timer = PartTimeEmployee.from_dict(record)
print(part_timer.payroll_slip())
