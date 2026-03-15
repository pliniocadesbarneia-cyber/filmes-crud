import sys
import os

# Garante que o Python encontre os módulos do projeto
sys.path.insert(0, os.path.dirname(__file__))

from database.connection import inicializar_banco
from services.filme_service import (
    cadastrar_filme,
    listar_filmes,
    buscar_filme_por_id,
    atualizar_filme,
    deletar_filme,
    buscar_filmes_por_titulo,
)
from utils.input_helper import coletar_dados_filme, input_valido


def exibir_menu():
    print("\n" + "=" * 50)
    print("       🎬  SISTEMA DE FILMES  🎬")
    print("=" * 50)
    print("  [1] Cadastrar novo filme")
    print("  [2] Listar todos os filmes")
    print("  [3] Buscar filme por título")
    print("  [4] Buscar filme por ID")
    print("  [5] Atualizar filme")
    print("  [6] Remover filme")
    print("  [0] Sair")
    print("=" * 50)


def main():
    inicializar_banco()
    print("\n🎬 Bem-vindo ao Sistema de Cadastro de Filmes!")

    while True:
        exibir_menu()
        opcao = input("👉 Escolha uma opção: ").strip()

        if opcao == "1":
            filme = coletar_dados_filme()
            cadastrar_filme(filme)

        elif opcao == "2":
            filtro = input("\n🔍 Filtrar por gênero? (deixe vazio para listar todos): ").strip()
            filmes = listar_filmes(genero=filtro if filtro else None)
            if filmes:
                print(f"\n📋 {len(filmes)} filme(s) encontrado(s):")
                for f in filmes:
                    print(f)
            else:
                print("\n📭 Nenhum filme encontrado.")

        elif opcao == "3":
            titulo = input_valido("\n🔍 Digite o título (ou parte dele): ")
            filmes = buscar_filmes_por_titulo(titulo)
            if filmes:
                for f in filmes:
                    print(f)
            else:
                print("\n📭 Nenhum filme encontrado.")

        elif opcao == "4":
            filme_id = input_valido("\n🔍 Digite o ID do filme: ", tipo=int)
            filme = buscar_filme_por_id(filme_id)
            print(filme if filme else "\n📭 Filme não encontrado.")

        elif opcao == "5":
            filme_id = input_valido("\n✏️  ID do filme a atualizar: ", tipo=int)
            filme = buscar_filme_por_id(filme_id)
            if not filme:
                print("\n❌ Filme não encontrado.")
                continue
            print(f"\n📋 Dados atuais: {filme}")
            print("\n📝 Digite os novos dados:")
            novo_filme = coletar_dados_filme()
            atualizar_filme(filme_id, novo_filme)

        elif opcao == "6":
            filme_id = input_valido("\n🗑️  ID do filme a remover: ", tipo=int)
            filme = buscar_filme_por_id(filme_id)
            if not filme:
                print("\n❌ Filme não encontrado.")
                continue
            confirma = input(f"\n⚠️  Tem certeza que deseja remover '{filme.titulo}'? (s/n): ")
            if confirma.lower() == "s":
                deletar_filme(filme_id)

        elif opcao == "0":
            print("\n👋 Até logo!")
            break

        else:
            print("\n⚠️  Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
    