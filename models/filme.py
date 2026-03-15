from dataclasses import dataclass
from typing import Optional


@dataclass
class Filme:
    """Representa um filme no sistema."""
    titulo: str
    diretor: str
    ano: int
    genero: str
    nota: float
    sinopse: Optional[str] = None
    id: Optional[int] = None
    criado_em: Optional[str] = None

    def __str__(self):
        return (
            f"\n{'='*50}\n"
            f"🎬 {self.titulo} ({self.ano})\n"
            f"   Diretor : {self.diretor}\n"
            f"   Gênero  : {self.genero}\n"
            f"   Nota    : {self.nota}/10 {'⭐' * int(self.nota // 2)}\n"
            f"   Sinopse : {self.sinopse or 'Não informada'}\n"
            f"{'='*50}"
        )