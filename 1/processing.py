def get_salaries(employees_with_salary: list[str]) -> list[float]:
  return [float(record.strip().split(',')[1]) for record in employees_with_salary if record.strip()]


def calculate_statistics(salaries: list[float]) -> dict:
  total = sum(salaries)
  average = total/len(salaries)

  return {
    'total': total,
    'average': average
  }

# test
if __name__ == "__main__":
  print(calculate_statistics(get_salaries(['Alex Korp,3000\n', 'Nikita Borisenko,2000\n', 'Sitarama Raju,1000'])))