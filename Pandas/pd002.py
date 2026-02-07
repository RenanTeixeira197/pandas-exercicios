import pandas as pd
import matplotlib.pyplot as plt

url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/desafios/alunos.csv'

pd.read_csv(url)


pandas02 = pd.read_csv(url)
'''print(pandas02)'''


#5 Calcular a média dos alunos

media_alunos = pandas02['Notas'].mean()
'''print(media_alunos)'''

#6 Conferir quantas notas únicas existem na base de dados

notas_unicas = len(pandas02['Notas'].unique())
'''print(notas_unicas)'''

#7 Analisar quais alunos possuem a maior média

maior_media = pandas02.groupby('Nome')[['Notas']].mean().sort_values('Notas', ascending=False)
'''print(maior_media)'''


#Criar um gráfico de barras com a base de dados

plt.bar(range(len(pandas02)), pandas02['Notas'])
plt.title('Boletim Bimestral')
plt.ylabel('Notas')
plt.show()