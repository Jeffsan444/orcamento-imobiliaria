
# Classe responsável por calcular o valor do aluguel
class Imovel:
    def __init__(self, tipo, quartos, garagem, vagas=0, criancas=True):
        # Define os atributos do imóvel
        self.tipo = tipo
        self.quartos = quartos
        self.garagem = garagem
        self.vagas = vagas
        self.criancas = criancas

    # Método para calcular o valor do aluguel
    def calcular_valor(self):
        valor = 0

        # Cálculo para apartamento
        if self.tipo == "apartamento":
            valor = 700

            # Caso tenha dois quartos
            if self.quartos == 2:
                valor += 200

            # Caso tenha garagem
            if self.garagem:
                valor += 300

            # Desconto de 5% se não possuir crianças
            if not self.criancas:
                valor -= valor * 0.05

        # Cálculo para casa
        elif self.tipo == "casa":
            valor = 900

            # Caso tenha dois quartos
            if self.quartos == 2:
                valor += 250

            # Caso tenha garagem
            if self.garagem:
                valor += 300

        # Cálculo para estúdio
        elif self.tipo == "estudio":
            valor = 1200

            # Duas vagas custam R$ 250
            if self.vagas >= 2:
                valor += 250

                # Vagas extras custam R$ 60 cada
                valor += (self.vagas - 2) * 60

        # Retorna o valor final do aluguel
        return round(valor, 2)
