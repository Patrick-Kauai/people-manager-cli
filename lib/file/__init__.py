from lib.interface import header, read_int, read_person, divider

def file_exists(file):
    try:
        with open(file, 'rt'):
            return True
    except OSError:
        return False

def create_file(file):
    try:
        with open(file, 'wt+'):
            print(f'Arquivo {file} criado com sucesso!')
    except OSError:
        print('Houve um ERRO na criação do arquivo!')

def show_file(file, title='PESSOAS CADASTRADAS'):
    try:
        with open(file, 'rt') as a:
            header(title)
            for i, line in enumerate(a):
                data = line.replace('\n', '').split(';')
                print(f"{i+1:<1} - {data[0]:<38}{data[1] + ' Anos':>8}", end='\n')
        divider()
    except OSError:
        print('Erro ao ler o arquivo!')

def register(file):
    header('NOVO CADASTRO')
    name, age = read_person()
    try:
        with open(file, 'at') as a:
            a.write(f'{name};{age}\n')
    except OSError:
        print('Houve um Erro ao escrever os dados!')
    else:
        print(f'Novo registro de {name} adicionado.')

def alter_line(file):
    try:
        with open(file, 'r') as a:
            lines = (a.readlines())
    except FileNotFoundError:
        print('Houve um Erro na abertura do arquivo!')
        return
    show_file(file,'ALTERAR LINHA')
    select = read_int('Selecione a linha que deseja alterar: ')

    if select < 1 or select > len(lines):
        print('Linha inválida!')
        return
    divider()
    name, age = read_person()

    lines[select-1] = f'{name};{age}\n'
    try:
        with open(file, 'w') as a:
            a.writelines(lines)
    except FileNotFoundError:
        print('Houve um Erro na abertura do arquivo!')
    else:
        divider()
        print(f'Registro {select} alterado para:')
        print(f"{select} - {name:<38}{str(age) + ' Anos':>8}", end='\n')

def delete_line(file):
    try:
        with open(file, 'r') as a:
            lines = (a.readlines())
    except FileNotFoundError:
        print('Houve um Erro na abertura do arquivo!')
        return
    show_file(file, 'EXCLUIR LINHA')
    select = read_int('Selecione a linha que deseja excluir: ')

    if select < 1 or select > len(lines):
        print('Linha inválida!')
        return
    divider()

    del lines[select -1]
    try:
        with open(file, 'w') as a:
            a.writelines(lines)
    except FileNotFoundError:
        print('Houve um Erro na abertura do arquivo!')
    else:
        divider()
        print(f'Registro Excluido com sucesso')
