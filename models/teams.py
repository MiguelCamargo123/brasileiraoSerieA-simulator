class Time:
    def __init__(
        self,
        nome: str,
        posicao_tabela: int,
        qualidade_ataque: int,
        qualidade_defesa: int,
    ) -> None:
        self.nome = nome
        self.posicao_tabela = posicao_tabela
        self.qualidade_ataque = qualidade_ataque
        self.qualidade_defesa = qualidade_defesa
        self.times: list[Time] = []

    def criador_time(
        self,
        nome: str,
        posicao_tabela: int,
        qualidade_ataque: int,
        qualidade_defesa: int,
    ) -> None:
        time = Time(nome, posicao_tabela, qualidade_ataque, qualidade_defesa)
        self.times.append(time)
