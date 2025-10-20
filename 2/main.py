from data import load_data
from utility import get_cat_dict

def get_cats_info(path):
  try:
    data=load_data(path)
  except (FileNotFoundError, UnicodeDecodeError, OSError) as e:
    print(f'Помилка при завантаженні файлу: {e}')
    return []
  
  if not data:
    return []
  
  return [cat for record in data if record.strip() and (cat := get_cat_dict(record))]
  
if __name__ == "__main__":
  print(get_cats_info('cats_info.txt'))
