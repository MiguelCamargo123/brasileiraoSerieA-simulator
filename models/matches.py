import json
from teams import Time


class Partida:
    def __init__(
        self,
        time_mandante: str,
        time_visitante: str,
        rodada: int,
        gols_mandante: int,
        gols_visitante: int,
        total_gols: int,
        realizada: bool,
    ) -> None:
        self.time_mandante = time_mandante
        self.time_visitante = time_visitante
        self.rodada = rodada
        self.gols_mandante = gols_mandante
        self.gols_visitante = gols_visitante
        self.total_gols = total_gols
        self.realizada = realizada


class gerenciadorPartida:
    def __init__(self) -> None:
        self.times: list[Time] = []

    def _carregar_times(self):
        try:
            with open('data/times.json', 'r', encoding='utf-8') as arquivo:
                dados = json.load(arquivo)

            self.times = []

            for time in dados:
                novo_time = Time(
                    time['nome'], time['qualidade_ataque'], time['qualidade_defesa']
                )
                self.times.append(novo_time)

        except FileNotFoundError:
            self.times = []

    def criar_partida(self, partida: Partida):
        self._carregar_times()
        lista_confrontos: list[Time] = random.sample(self.times, len(self.times))
