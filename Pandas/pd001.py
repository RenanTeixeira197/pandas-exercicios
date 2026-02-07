import pandas as pd

#1 Importe o Arquivo csv
url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/desafios/alunos.csv'

#Armazene em DataFrame
pandas = pd.read_csv(url)
print(pandas)


#2 Visualizar as 7 primeiras linhas

'''cabeçalho = pandas.head(7)
print(cabeçalho)'''

#3 Visualizar as 5 ultimas linhas 
'''
rodape = pandas.tail(5)
print(rodape)'''

#4 Explorar as colunas do DataFrame e analisar os tipos de dados presentes em cada coluna

dados_pandas = type(pandas)
print(dados_pandas)