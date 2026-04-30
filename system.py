from lib.file import file_exists, create_file, show_file, register, alter_line, delete_line
from lib.interface import header, menu
from time import sleep

file = 'records.txt'

if not file_exists(file):
    create_file(file)

options = ['Ver pessoas cadastradas','Cadastrar nova Pessoa','Alterar cadastro','Excluir linha','Sair do sistema']

while True:
    try:
        option = menu(options)
        if option == 1:
            show_file(file)
        elif option == 2:
            register(file)
        elif option == 3:
            alter_line(file)
        elif option == 4:
            delete_line(file)
        elif option == 5:
            header('Saindo do sistema... Até logo!')
            break
        else:
            print('\033[31mERRO! Digite uma opção válida!\033[m')
        sleep(1)
    except KeyboardInterrupt:
        print('\033[31m\nPrograma encerrado pelo usuário.\033[m')
        break
