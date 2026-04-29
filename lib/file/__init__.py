from lib.interface import header, readint

def file_exists(name):
    try:
        a = open(name, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def create_file(name):
    try:
        a = open(name, 'wt+')
        a.close()
    except OSError:
        print('Houve um ERRO na criação do arquivo!')
    else:
        print(f'Arquivo {name} criado com sucesso!')


def show_file(name):
    try:
        with open(name, 'rt') as a:
            header('PESSOAS CADASTRADAS')
            for line in a:
                data = line.replace('\n', '').split(';')
                print(f"{data[0]:<42}{data[1] + ' Anos':>8}", end='\n')
    except OSError:
        print('Erro ao ler o arquivo!')

def register(file):
    header('NOVO CADASTRO')
    name = str(input('Nome: ')).strip()
    age = readint('Idade: ')
    try:
        a = open(file, 'at')
    except FileNotFoundError:
        print('Houve um Erro na abertura do arquivo!')
    else:
        try:
            a.write(f'{name};{age}\n')
        except OSError:
            print('Houve um Erro ao escrever os dados!')
        else:
            print(f'Novo registro de {name} adicionado.')
