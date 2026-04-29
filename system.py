from lib.file import file_exists, create_file, show_file, register
from lib.interface import header, menu
from time import sleep

file = 'records.txt'

if not file_exists(file):
    create_file(file)


options = ['Ver pessoas cadastradas','Cadastrar nova Pessoa','Ver Sair do sistema']

while True:
    option = menu(options)
    if option == 1:
        show_file(file)
    elif option == 2:
        register(file)
    elif option == 3:
        header('Saindo do sistema... Até logo!')
        break
    elif option is None:
        break
    else:
        print('\033[31mERRO! Digite uma opção válida!\033[m')
    sleep(1)