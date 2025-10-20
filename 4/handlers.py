from utils import validate_input_contact_args

def add_contact(args, contacts):
    try:
        validate_input_contact_args(args)
    except ValueError as e:
        return f'Помилка: {e}'

    name, phone = args
    if name in contacts:
        return "Контакт із таким ім'ям вже існує."
    
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    try:
        validate_input_contact_args(args)
    except ValueError as e:
        return f'Помилка: {e}'
    
    name, phone = args
       
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Контакту із таким ім'ям не існує."

def show_phone(args, contacts):
    if len(args) != 1:
        return "Потрібно вказати ім'я"
    
    name = args[0]

    if name in contacts:
        return contacts[name]
    else:
        return 'Такого контакту немає'

def show_all(contacts):
    return contacts