# People Manager CLI

Sistema simples de gerenciamento de pessoas via linha de comando em Python.

## Estrutura

```
people-manager-cli-main/
├── lib/
│   ├── file/__init__.py       # Manipulação de arquivos
│   └── interface/__init__.py  # Menus e entrada de dados
├── records.txt                # Gerado automaticamente
├── README.md
└── system.py                  # Ponto de entrada
```

## Como executar

```bash
python system.py
```

## Funcionalidades

- Ver pessoas cadastradas
- Cadastrar nova pessoa (nome e idade)
- Sair do sistema

Os dados são salvos em `records.txt` no formato `Nome;Idade`.