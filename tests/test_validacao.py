from validacao import LIMITE_CARACTERES_PROMPT, validar_prompt


def test_prompt_valido_passa():
    assert validar_prompt("Olá, tudo bem?") is None


def test_prompt_vazio_e_recusado():
    assert validar_prompt("") is not None
    assert validar_prompt("   ") is not None


def test_prompt_no_limite_passa():
    assert validar_prompt("a" * LIMITE_CARACTERES_PROMPT) is None


def test_prompt_acima_do_limite_e_recusado():
    erro = validar_prompt("a" * (LIMITE_CARACTERES_PROMPT + 1))
    assert erro is not None
    assert str(LIMITE_CARACTERES_PROMPT) in erro
