import pandas as pd


url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/desafios/alunos.csv'

alunos = pd.read_csv(url)


#1) Verifique se a base de dados possui dados nulos e, caso tenha, realize o tratamento desses dados nulos da forma que achar mais coerente com a situação.

dados_nulos = alunos.isnull()
'''print(dados_nulos)'''

filtrar_dados = alunos.isnull().sum()
'''print(filtrar_dados)'''

remover_nulos = alunos.dropna()
'''print(remover_nulos)'''

#2) Os alunos "Alice" e "Carlos", não fazem mais parte da turma. Sendo assim, remova-os da base de dados.

alunos_filtrados = alunos[~alunos['Nome'].isin(['Alice', 'Carlos'])]
print(alunos_filtrados)
#3) Aplique um filtro que selecione apenas os alunos que foram aprovados.

alunos_aprovados = alunos[alunos['Aprovado'] == True]
print(alunos_aprovados)

#4) Salve o DataFrame que possui apenas os alunos aprovados em um arquivo csv chamado "alunos_aprovados.csv".

alunos_aprovados.to_csv('alunos_aprovados.csv', index=False)


#Extra: Ao conferir as notas dos alunos aprovados, notamos que algumas notas estavam incorretas. As alunas que tiraram nota 7.0, na verdade, tinham um ponto extra que não foi contabilizado. Sendo assim, substitua as notas 7.0 da base de dados por 8.0. Dica: pesquise pelo método replace.
alunos_aprovados['Nota'] = alunos_aprovados['Nota'].replace(7.0, 8.0)
print(alunos_aprovados)