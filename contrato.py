
import csv

# Classe responsável por gerar o contrato e o arquivo CSV
class Contrato:

    # Método para gerar o arquivo CSV com 12 parcelas
    def gerar_csv(self, valor):
        # Abre/cria o arquivo parcelas.csv
        with open("parcelas.csv", "w", newline="") as arquivo:
            escritor = csv.writer(arquivo)

            # Cabeçalho do arquivo
            escritor.writerow(["Mês", "Valor"])

            # Gera as 12 parcelas
            for mes in range(1, 13):
                escritor.writerow([mes, valor])

