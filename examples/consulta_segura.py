"""Exemplo defensivo: busca por rótulo sem inserir dados no texto SQL."""

import sqlite3


def buscar_item(conexao: sqlite3.Connection, rotulo: str) -> tuple[str] | None:
    """Retorna o rótulo cadastrado, ou None quando não existe."""
    return conexao.execute(
        "SELECT rotulo FROM itens WHERE rotulo = ?",
        (rotulo,),
    ).fetchone()
