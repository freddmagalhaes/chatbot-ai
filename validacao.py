"""Validação de entrada do chat, sem depender do Streamlit."""

LIMITE_CARACTERES_PROMPT = 4000


def validar_prompt(prompt: str) -> str | None:
    """Devolve a mensagem de erro, ou None se o prompt pode ser enviado."""
    if not prompt or not prompt.strip():
        return "Digite uma mensagem antes de enviar."
    if len(prompt) > LIMITE_CARACTERES_PROMPT:
        return (
            f"Mensagem muito longa ({len(prompt)} caracteres). "
            f"O limite é {LIMITE_CARACTERES_PROMPT} caracteres."
        )
    return None
