
# Importa as classes dos outros arquivos
from imovel import Imovel
from contrato import Contrato

# Mensagem inicial do sistema
print("Sistema de Orçamento - Imobiliária R.M")
print("Tipos disponíveis: apartamento, casa ou estudio")

# Entrada de dados do usuário
tipo = input("Tipo do imóvel: ").lower()
quartos = int(input("Quantidade de quartos: "))

# Variáveis iniciais
garagem = False
vagas = 0
criancas = True

# Pergunta sobre garagem para casa e apartamento
if tipo != "estudio":
    garagem = input("Possui garagem? (s/n): ") == "s"

# Pergunta sobre crianças apenas para apartamento
if tipo == "apartamento":
    criancas = input("Possui crianças? (s/n): ") == "s"

# Pergunta quantidade de vagas apenas para estúdio
if tipo == "estudio":
    vagas = int(input("Quantidade de vagas: "))

# Cria o objeto do imóvel
imovel = Imovel(tipo, quartos, garagem, vagas, criancas)

# Calcula o valor final do aluguel
valor_final = imovel.calcular_valor()

# Cria o contrato e gera o arquivo CSV
contrato = Contrato()
contrato.gerar_csv(valor_final)

# Exibe o resultado final
print("\nValor do aluguel mensal: R$", valor_final)
print("Contrato: R$ 2.000,00 em até 5x")
print("Arquivo parcelas.csv gerado.")

