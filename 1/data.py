def load_data(filename: str) -> list[str]:
  try:
    with open(filename, 'r', encoding='utf-8') as file:
      return file.readlines()
  # except (FileNotFoundError, UnicodeDecodeError, OSError):
  #   []
  except FileNotFoundError:
    raise FileNotFoundError('Не вдалося знайти файл')
  except UnicodeDecodeError as e:
    raise ValueError('Файл пошкоджений або має неправильне кодування') from e
  except OSError as e:
    raise OSError(f'Помилка читання файлу: {e}')
  
# test
if __name__ == "__main__":
  print(load_data('salary_list.txt'))