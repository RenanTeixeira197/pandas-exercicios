import pandas as pd


url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/desafios/alunos.csv'


pontos_extras = pd.read_csv(url)
'''print(pontos_extras)'''


#1) Os alunos participaram de uma atividade extracurricular e ganharam pontos extras. Esses pontos extras correspondem a 40% da nota atual de cada um deles. Com base nisso, crie uma coluna chamada "Pontos_extras" que contenha os pontos extras de cada aluno, ou seja, 40% da nota atual deles.

pontos_extras['Pontos_extras'] = pontos_extras['Notas'] * 0.4
'''print(pontos_extras)'''

#2) Crie mais uma coluna, chamada "Notas_finais" que possua as notas de cada aluno somada com os pontos extras.

pontos_extras['Notas_finais'] = pontos_extras['Notas'] + pontos_extras['Pontos_extras']
'''print(pontos_extras)'''

'''
3) Como houve uma pontuação extra, alguns alunos que não tinham sido aprovados antes podem ter sido aprovados agora. Com base nisso, crie uma coluna chamada "Aprovado_final" com os seguintes valores:

True: caso o aluno esteja aprovado (nota final deve ser maior ou igual a 6);
False: caso o aluno esteja reprovado (nota final deve ser menor que 6).

'''
pontos_extras['Aprovado_final'] = pontos_extras['Notas_finais'] >= 6
'''print(pontos_extras)'''

#4) Faça uma seleção e verifique quais alunos não tinham sido aprovados anteriormente, mas foram aprovados após a soma dos pontos extras.

alunos_reprovados = pontos_extras[(pontos_extras['Notas'] < 6) & (pontos_extras['Aprovado_final'] == True)]
'''print(alunos_reprovados)'''

alunos_reprovados.to_csv('alunos_reprovados.csv')

alunos_aprovados_final = pontos_extras[(pontos_extras['Notas'] > 6) & (pontos_extras['Aprovado_final'] == True)]
'''print(alunos_aprovados_final)'''

alunos_aprovados_final.to_csv('aprovados_final.csv')