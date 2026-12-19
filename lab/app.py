"""
Laboratório educacional de AppSec — Análise Defensiva de Vulnerabilidades.

Esta é a versão CORRIGIDA do laboratório: a função autenticar() utiliza
consultas SQL parametrizadas com placeholders (?) do SQLite.

Observações importantes:
- Utiliza SQLite em memória (:memory:) com dados fictícios.
- O armazenamento de senhas em texto puro é apenas uma simplificação didática.
- NÃO utilize este código em produção.
"""

import sqlite3


def criar_banco_em_memoria() -> sqlite3.Connection:
    """Cria um banco SQLite em memória e popula com um usuário fictício."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
        """
    )

    # Usuário fictício apenas para fins de laboratório
    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES ('estudante', 'senha123')"
    )
    conexao.commit()
    return conexao


def autenticar(conexao: sqlite3.Connection, username: str, password: str) -> bool:
    """
    Verifica se as credenciais existem no banco usando consulta parametrizada.

    A query utiliza placeholders (?) do SQLite e passa os valores separadamente
    em uma tupla, protegendo a função contra a SQL Injection demonstrada.
    """
    cursor = conexao.cursor()

    # Consulta parametrizada: o SQLite trata os valores estritamente como dados
    query = "SELECT id, username FROM usuarios WHERE username = ? AND password = ?"

    cursor.execute(query, (username, password))
    resultado = cursor.fetchone()
    return resultado is not None


def main() -> None:
    conexao = criar_banco_em_memoria()

    print("=== Laboratório Local de Autenticação (SQLite em memória) ===")
    username = input("Usuário: ")
    password = input("Senha: ")

    if autenticar(conexao, username, password):
        print("Acesso permitido.")
    else:
        print("Usuário ou senha inválidos.")

    conexao.close()


if __name__ == "__main__":
    main()
