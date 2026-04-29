def line(s=50):
    print('-' * s)

def header(txt, s=50):
    print('-' * s,txt.center(s), '-' * s, sep='\n')

def menu(options):
    header('MENU PRINCIPAL')
    for c in range(0, len(options)):
        print(f'\033[33m{c+1}- \033[34m{options[c]}\033[m')
    line()
    option = readint('\033[32mSua Opção: \033[m')
    return option

def readint(msg):
    while True:
        try:
            value = int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO! Por favor, digite um número inteiro válido.\033[m')
            continue
        except KeyboardInterrupt:
            print('\033[31mUsuário cancelou o programa.\033[m')
            return None
        else:
            return value