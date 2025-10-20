def get_cat_dict(cat_info_str: str) -> dict:
  if not cat_info_str:
    print('Порожній рядок')
    return None

  parsed_info=[item.strip() for item in cat_info_str.split(',')]

  if len(parsed_info) < 3:
    print(f'Некоректний рядок: {cat_info_str}')
    return None
  
  cat_id, name, age = parsed_info[:3]
  
  if not age.replace('.', '', 1).isdigit() or age.count('.') > 1:
    print(f'Некоректне значення віку в записі: {cat_info_str}')
    return None


  return {
    'id': cat_id,
    'name': name,
    'age': age,
  }

# test
if __name__ == "__main__":
  print(get_cat_dict('60b90c2e13067a15887e1ae3,Barsik,2')) # Correct output
  print(get_cat_dict('')) # None
  print(get_cat_dict('Barsik,2')) # None