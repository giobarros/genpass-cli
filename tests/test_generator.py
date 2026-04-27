import pytest
import string
from src.generator import generate_password, PasswordError

def test_password_length():
    """Valida que a senha tenha o comprimento exato solicitado."""
    length = 25
    pwd = generate_password(length=length)
    assert len(pwd) == length

def test_guaranteed_characters():
    """Valida que a senha contenha pelo menos um caractere de cada categoria ativa."""
    for _ in range(50):
        pwd = generate_password(length=8, use_uppercase=True, use_numbers=True, use_special=True)
        assert any(c.isupper() for c in pwd), f"Faltou maiúscula em: {pwd}"
        assert any(c.isdigit() for c in pwd), f"Faltou número em: {pwd}"
        assert any(c in string.punctuation for c in pwd), f"Faltou caractere especial em: {pwd}"

def test_no_numbers_strictly():
    """Valida que nenhum número apareça quando a opção está desativada."""
    for _ in range(20):
        pwd = generate_password(use_numbers=False)
        assert not any(c.isdigit() for c in pwd)

def test_no_special_chars_strictly():
    """Valida que nenhum caractere especial apareça quando desativado."""
    for _ in range(20):
        pwd = generate_password(use_special=False)
        assert not any(c in string.punctuation for c in pwd)

def test_only_lowercase_when_others_disabled():
    """Valida que se desabilitarmos tudo, a senha tenha apenas minúsculas."""
    pwd = generate_password(length=10, use_uppercase=False, use_numbers=False, use_special=False)
    assert pwd.islower()
    assert pwd.isalpha()

def test_minimum_length_error():
    """Valida que o erro customizado seja lançado para tamanhos menores que 4."""
    with pytest.raises(PasswordError):
        generate_password(length=3)

def test_uniqueness():
    """Valida que o gerador não está repetindo senhas (unicidade)."""
    passwords = set()
    total_samples = 100
    for _ in range(total_samples):
        pwd = generate_password(length=12)
        passwords.add(pwd)
    assert len(passwords) == total_samples