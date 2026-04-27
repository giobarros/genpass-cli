import secrets
import string

class PasswordError(Exception):
    """Exceção base para erros do gerador de senhas."""
    pass

def generate_password(
    length: int = 12,
    use_uppercase: bool = True,
    use_numbers: bool = True,
    use_special: bool = True
) -> str:
    if length < 4:
        raise PasswordError("O comprimento mínimo para uma senha segura é 4 caracteres.")

    categories = [
        (use_uppercase, string.ascii_uppercase),
        (use_numbers, string.digits),
        (use_special, string.punctuation),
        (True, string.ascii_lowercase)
    ]

    active_chars = "".join([chars for active, chars in categories if active])
    
    required_chars = [secrets.choice(chars) for active, chars in categories if active]
    
    remaining_length = length - len(required_chars)
    all_chars = [secrets.choice(active_chars) for _ in range(remaining_length)]
    
    password_list = required_chars + all_chars
    
    secrets.SystemRandom().shuffle(password_list)
    
    return "".join(password_list)