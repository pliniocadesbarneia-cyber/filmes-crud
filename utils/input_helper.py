from models.filme import Filme


def input_valido(mensagem: str, tipo=str, obrigatorio: bool = True):
    """Lê input do usuário com validação de tipo."""
    while True:
        valor = input(mensagem).strip()
        if not valor and not obrigatorio:
            return None
        if not valor:
            print("⚠️  Este campo é obrigatório.")
            continue
        try:
            return tipo(valor)
        except ValueError:
            print(f"⚠️  Valor inválido. Esperado: {tipo.__name__}.")


def coletar_dados_filme() -> Filme:
    """Coleta os dados do filme via terminal."""
    print("\n📋 Preencha os dados do filme:")
    titulo   = input_valido("   Título    : ")
    diretor  = input_valido("   Diretor   : ")
    ano      = input_valido("   Ano       : ", tipo=int)
    genero   = input_valido("   Gênero    : ")
    nota     = input_valido("   Nota (0-10): ", tipo=float)
    sinopse  = input_valido("   Sinopse   : ", obrigatorio=False)

    return Filme(titulo=titulo, diretor=diretor, ano=ano,
                 genero=genero, nota=nota, sinopse=sinopse)