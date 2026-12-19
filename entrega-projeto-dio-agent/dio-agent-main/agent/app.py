import hashlib
import hmac
import logging
import secrets
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).with_name("banco_de_dados.db")
ITERATIONS = 600_000
MAX_USUARIO = 256
MAX_SENHA = 1_024

logger = logging.getLogger(__name__)


def hash_senha(senha: str) -> str:
    """Gera um hash PBKDF2 com salt aleatório para persistir no banco."""
    if not isinstance(senha, str) or not senha or len(senha) > MAX_SENHA:
        raise ValueError("Senha inválida.")

    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERATIONS
    )
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${digest.hex()}"


def _verificar_hash(senha: str, senha_hash: str) -> bool:
    """Verifica somente hashes no formato produzido por hash_senha()."""
    try:
        algoritmo, iteracoes, salt_hex, digest_hex = senha_hash.split("$", 3)
        if algoritmo != "pbkdf2_sha256" or int(iteracoes) != ITERATIONS:
            return False
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
        if len(salt) != 16 or len(digest_armazenado) != 32:
            return False

        digest_recebido = hashlib.pbkdf2_hmac(
            "sha256", senha.encode("utf-8"), salt, ITERATIONS
        )
        return hmac.compare_digest(digest_recebido, digest_armazenado)
    except (AttributeError, TypeError, ValueError):
        return False


def fazer_login(usuario: str, senha: str) -> str:
    if (
        not isinstance(usuario, str)
        or not usuario
        or len(usuario) > MAX_USUARIO
        or not isinstance(senha, str)
        or not senha
        or len(senha) > MAX_SENHA
    ):
        return "Acesso negado."

    conexao = None
    try:
        conexao = sqlite3.connect(DB_PATH)
        resultado = conexao.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        ).fetchone()
    except sqlite3.Error:
        # Não exponha detalhes do banco nem credenciais ao cliente.
        logger.exception("Falha ao consultar credenciais de autenticação.")
        return "Acesso negado."
    finally:
        if conexao is not None:
            conexao.close()

    if resultado and _verificar_hash(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso negado."
