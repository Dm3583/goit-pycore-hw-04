import sys
from pathlib import Path
from colorama import Fore


def iterate_folder(path: Path, prefix='') -> None:
  files = list(path.iterdir())

  for index, el in enumerate(files):
    is_last_element = index == len(files) - 1
    connector = '└── ' if is_last_element else '├── '

    color=Fore.BLUE if el.is_dir() else Fore.GREEN
    print(f'{prefix}{connector}{color}{el.name}{Fore.RESET}')
    
    if el.is_dir():
      extension = '    ' if is_last_element else '|   '
      iterate_folder(el, prefix + extension)

def main():
    if len(sys.argv) < 2:
       print('Треба вказати шлях до теки як аргумент')

    path_arg=sys.argv[1]
    path=Path(path_arg)

    if not path.exists():   
        print(f'❌ Такого шляху не існує: {path}')
        return

    if not path.is_dir():
        print(f'❌ Цей шлях не є текою {path}')
        return
    
    print(f'📂 Дерево теки: {path.resolve()}')
    iterate_folder(Path(path))

if __name__ == "__main__":
    main()