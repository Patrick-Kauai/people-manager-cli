def divider(s=50):
    print('-' * s)

def header(txt, s=50):
    print('-' * s,txt.center(s), '-' * s, sep='\n')

def menu(options):
    header('MENU PRINCIPAL')
    for c in range(0, len(options)):
        print(f'\033[33m{c+1}- \033[34m{options[c]}\033[m')
    divider()
    option = read_int('\033[32mSua Opção: \033[m')
    return option

def read_int(msg):
    while True:
        try:
            value = int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO! Por favor, digite um número inteiro válido.\033[m')
            continue
        except KeyboardInterrupt:
            raise
        else:
            return value

def read_person():
    while True:
        try:
            name = str(input('name: ')).strip()
            if not name:
                print('\033[31mERRO! Por favor, digite valor válido.\033[m')
                continue
            if name.isdigit():
                print('\033[31mERRO! Nome não pode ser númerico.\033[m')
                continue
        except KeyboardInterrupt:
            raise
        else:
            break
    while True:
        age = read_int('idade: ')

        if not (0 < age < 120):
            print('\033[31mERRO! Digite uma idade entre 1 e 120.\033[m')
            continue
        else:
            return name, age
