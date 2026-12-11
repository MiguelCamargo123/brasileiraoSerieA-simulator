class Time:
    def __init__(
        self,
        nome: str,
        qualidade_ataque: int,
        qualidade_defesa: int,
    ) -> None:
        self.nome = nome
        self.qualidade_ataque = qualidade_ataque
        self.qualidade_defesa = qualidade_defesa

    def __str__(self) -> str:
        return self.nome


class Campeonato:
    def __init__(self) -> None:
        self.times: list[Time] = []

    def criador_times(
        self,
        nome: str,
        qualidade_ataque: int,
        qualidade_defesa: int,
    ) -> None:
        time = Time(nome, qualidade_ataque, qualidade_defesa)
        if len(self.times) < 20:
            self.times.append(time)
        else:
            print('Ja tem 20 times na Serie A')

    def times_no_campeonato(self) -> None:
        for times in self.times:
            print(times)


campeonato = Campeonato()

campeonato.criador_times('Corinthians', 85, 84)
campeonato.times_no_campeonato()
