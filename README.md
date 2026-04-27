# GenPass CLI - Gerador de Senhas Seguras

Ferramenta de linha de comando (CLI) desenvolvida em Python para geração de senhas criptograficamente seguras.

O projeto foi construído com foco em boas práticas de Qualidade de Software (QA), incluindo arquitetura limpa, validações robustas e testes automatizados.

---

## Objetivo

Fornecer uma aplicação interativa onde o usuário pode definir regras para geração de senhas (tamanho e tipos de caracteres), utilizando o módulo `secrets` do Python para garantir segurança adequada para uso real.

---

## Tecnologias Utilizadas

- Python 3.x  
- Click (interface de linha de comando)  
- Pytest (testes automatizados)  
- Secrets (geração criptograficamente segura)  

---

## Funcionalidades

A aplicação funciona em um loop interativo com três ações principais:

- Gerar: cria uma senha com base nas configurações atuais  
- Configurar: permite alterar:
  - tamanho da senha  
  - uso de letras maiúsculas  
  - uso de números  
  - uso de símbolos  
- Sair: encerra a aplicação  

---

## Qualidade e Testes

A suíte de testes cobre cenários críticos para garantir confiabilidade:

- Validação de comprimento da senha  
- Garantia de inclusão de tipos ativos  
- Exclusão de tipos desativados  
- Validação de limite mínimo (>= 4 caracteres)  
- Teste de unicidade (entropia)  

## Executar os testes

Execute o comando abaixo para rodar a suíte de testes:

```bash
pytest
```

## Estrutura do Projeto
```
genpass-cli/
├── src/
│   ├── __init__.py
│   ├── generator.py
│   └── cli.py
├── tests/
│   ├── __init__.py
│   └── test_generator.py
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Como Executar

### Clonar o repositório
```bash
git clone https://github.com/SEU-USUARIO/genpass-cli.git
cd genpass-cli
```

### Instalar dependências
```bash
pip install -r requirements.txt
```

### Executar aplicação
```bash
python -m src.cli
```
---

## Aprendizados
- Separação de responsabilidades (CLI vs lógica de negócio)
- Criação de testes automatizados com Pytest
- Validação de regras de negócio
- Uso de geração segura com secrets
- Organização de projeto para manutenção e escalabilidade

---

## Autora
Giovanna Souza Barros