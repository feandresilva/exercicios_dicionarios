alunos = [
    {
        "nome": "Fulano",
        "notas": [9.0, 6.5, 7.4, 8.9]
    },
    {
        "nome": "Alice",
        "notas": [5.1, 7.5, 6.9, 8,1]
    },
    {
        "nome": "Carlos",
        "notas": [7.0, 8.0, 9.1, 8.5]
    }
]

for aluno in alunos:
    print(aluno["nome"], sum(aluno["notas"]) / len(aluno["notas"]))