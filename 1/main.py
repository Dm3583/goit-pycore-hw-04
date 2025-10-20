from data import load_data
from processing import calculate_statistics, get_salaries

def total_salary(path: str) -> tuple[float, float]:
  try:
    data=load_data(path)
  except (FileNotFoundError, UnicodeDecodeError, OSError) as e:
    print(f'Помилка при завантаженні файлу: {e}')
    return (0.0, 0.0)
  
  salaries=get_salaries(data)

  if not salaries:
    return (0.0, 0.0)
  
  stats=calculate_statistics(salaries)

  return (stats.get('total', 0.0), stats.get('average', 0.0))


if __name__ == "__main__":
  # Wrong file path
  total, average = total_salary("path/to/salary_file.txt")
  print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
  
  # salary_list.txt
  total, average = total_salary("salary_list.txt")
  print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")