from database.connection import get_connection
from models.filme import Filme
from typing import Optional


def cadastrar_filme(filme: Filme) -> int:
    """Cadastra um novo filme e retorna o ID gerado."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO filmes (titulo, diretor, ano, genero, nota, sinopse)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (filme.titulo, filme.diretor, filme.ano, filme.genero, filme.nota, filme.sinopse))

    filme_id = cursor.lastrowid
    conn.commit()
    conn.close()

    print(f"\n✅ Filme '{filme.titulo}' cadastrado com sucesso! (ID: {filme_id})")
    return filme_id


def listar_filmes(genero: Optional[str] = None) -> list[Filme]:
    """Lista todos os filmes, com filtro opcional por gênero."""
    conn = get_connection()
    cursor = conn.cursor()

    if genero:
        cursor.execute("SELECT * FROM filmes WHERE genero = ? ORDER BY nota DESC", (genero,))
    else:
        cursor.execute("SELECT * FROM filmes ORDER BY nota DESC")

    rows = cursor.fetchall()
    conn.close()

    filmes = [
        Filme(
            id=row["id"],
            titulo=row["titulo"],
            diretor=row["diretor"],
            ano=row["ano"],
            genero=row["genero"],
            nota=row["nota"],
            sinopse=row["sinopse"],
            criado_em=row["criado_em"]
        )
        for row in rows
    ]
    return filmes


from database.connection import get_connection
from models.filme import Filme
from typing import Optional


def cadastrar_filme(filme: Filme) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO filmes (titulo, diretor, ano, genero, nota, sinopse)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (filme.titulo, filme.diretor, filme.ano, filme.genero, filme.nota, filme.sinopse))
    filme_id = cursor.lastrowid
    conn.commit()
    conn.close()
    print(f"\n✅ Filme '{filme.titulo}' cadastrado com sucesso! (ID: {filme_id})")
    return filme_id


def listar_filmes(genero=None):
    conn = get_connection()
    cursor = conn.cursor()
    if genero:
        cursor.execute("SELECT * FROM filmes WHERE genero = ? ORDER BY nota DESC", (genero,))
    else:
        cursor.execute("SELECT * FROM filmes ORDER BY nota DESC")
    rows = cursor.fetchall()
    conn.close()
    return [Filme(id=row["id"], titulo=row["titulo"], diretor=row["diretor"], ano=row["ano"], genero=row["genero"], nota=row["nota"], sinopse=row["sinopse"], criado_em=row["criado_em"]) for row in rows]


def buscar_filme_por_id(filme_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM filmes WHERE id = ?", (filme_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    return Filme(id=row["id"], titulo=row["titulo"], diretor=row["diretor"], ano=row["ano"], genero=row["genero"], nota=row["nota"], sinopse=row["sinopse"], criado_em=row["criado_em"])


def atualizar_filme(filme_id, filme):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE filmes
        SET titulo = ?, diretor = ?, ano = ?, genero = ?, nota = ?, sinopse = ?
        WHERE id = ?
    """, (filme.titulo, filme.diretor, filme.ano, filme.genero, filme.nota, filme.sinopse, filme_id))
    atualizado = cursor.rowcount > 0
    conn.commit()
    conn.close()
    if atualizado:
        print(f"\n✅ Filme ID {filme_id} atualizado com sucesso!")
    else:
        print(f"\n❌ Filme ID {filme_id} não encontrado.")
    return atualizado


def deletar_filme(filme_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM filmes WHERE id = ?", (filme_id,))
    deletado = cursor.rowcount > 0
    conn.commit()
    conn.close()
    if deletado:
        print(f"\n✅ Filme ID {filme_id} removido com sucesso!")
    else:
        print(f"\n❌ Filme ID {filme_id} não encontrado.")
    return deletado


def buscar_filmes_por_titulo(titulo):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM filmes WHERE titulo LIKE ? ORDER BY ano DESC", (f"%{titulo}%",))
    rows = cursor.fetchall()
    conn.close()
    return [Filme(id=row["id"], titulo=row["titulo"], diretor=row["diretor"], ano=row["ano"], genero=row["genero"], nota=row["nota"], sinopse=row["sinopse"]) for row in rows]