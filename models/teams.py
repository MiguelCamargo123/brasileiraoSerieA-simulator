import json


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

    def _salvar_json(self) -> None:
        dados: list[dict[str, str | int]] = []

        for time in self.times:
            dados.append(
                {
                    'nome': time.nome,
                    'qualidade_ataque': time.qualidade_ataque,
                    'qualidade_defesa': time.qualidade_defesa,
                }
            )

        with open('data/times.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    def _carregar_json(self) -> None:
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

    def criador_times(
        self,
        nome: str,
        qualidade_ataque: int,
        qualidade_defesa: int,
    ) -> None:
        time = Time(nome, qualidade_ataque, qualidade_defesa)
        if len(self.times) < 20:
            self.times.append(time)
            self._salvar_json()
        else:
            print('Ja tem 20 times na Serie A')

    def times_no_campeonato(self) -> None:
        for times in self.times:
            print(times)


campeonato = Campeonato()

campeonato.criador_times('Corinthians', 85, 84)
campeonato.times_no_campeonato()
