import click
from src.generator import generate_password, PasswordError

@click.command()
def main():
    """GenPass CLI: Controle total do usuário."""
    
    length = 12
    use_upper = True
    use_nums = True
    use_spec = True

    click.clear()
    click.secho("=== GenPass CLI: Configurações Atuais ===", fg='blue', bold=True)

    while True:
        click.echo(f"\n[ Regras: Tamanho={length} | Maiúsculas={use_upper} | Números={use_nums} | Especiais={use_spec} ]")
        
        action = click.prompt(
            "Escolha uma ação",
            type=click.Choice(['g', 'c', 's'], case_sensitive=False),
            default='g',
            show_choices=False,
            prompt_suffix=' [ (G)erar | (C)onfigurar | (S)air ]: '
        )

        if action.lower() == 's':
            break

        if action.lower() == 'c':
            length = click.prompt("Novo tamanho", type=int, default=length)
            use_upper = click.confirm("Incluir letras maiúsculas?", default=use_upper)
            use_nums = click.confirm("Incluir números?", default=use_nums)
            use_spec = click.confirm("Incluir caracteres especiais?", default=use_spec)
            click.secho("Configurações atualizadas!", fg='green')
            continue

        if action.lower() == 'g':
            try:
                pwd = generate_password(
                    length=length,
                    use_uppercase=use_upper,
                    use_numbers=use_nums,
                    use_special=use_spec
                )
                click.secho(f"\n Senha: {pwd}", fg='yellow', bold=True)
            except PasswordError as e:
                click.secho(f" Erro: {e}", fg='red')

if __name__ == '__main__':
    main()