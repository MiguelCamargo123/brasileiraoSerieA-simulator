import json
import random
from teams import Time


class Partida:
    def __init__(
        self,
        time_mandante: Time,
        time_visitante: Time,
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
        self.lista_confronto: list[tuple[Time, Time]] = []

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

    def criar_rodada(self):
        self._carregar_times()
        lista_times_conf: list[Time] = random.sample(self.times, len(self.times))

        for i in range(0, len(lista_times_conf), 2):
            confronto = (lista_times_conf[i], lista_times_conf[i + 1])

            self.lista_confronto.append(confronto)

    def simular_rodada(self):
        for confronto in self.lista_confronto:
            time1 = confronto[0]
            time2 = confronto[1]

            ataque1 = time1.qualidade_ataque
            ataque2 = time2.qualidade_ataque

            defesa1 = time1.qualidade_defesa
            defesa2 = time2.qualidade_defesa

            if ataque1
