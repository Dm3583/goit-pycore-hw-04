def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def validate_input_contact_args(args):
    if len(args) != 2:
        raise ValueError("Потрібно вказати два аргументи: ім'я та номер телефону")
    
    name, phone = args

    if not name.isalnum():
        raise ValueError("Ім'я може містити лише літери та цифри")
    
    if not phone.isdigit():
        raise ValueError("Номер телефону повинен містити лише цифри")