
class Crud:
    def __init__(self):
        pass

    def colunas(self):
        lista = []

        colunas = [
            'alunos.id', 'alunos.nome', 'alunos.profissao',
            'alunos.nascimento', 'alunos.sexo', 'alunos.peso',
            'alunos.altura', 'alunos.nacionalidade',
            'cursos.id', 'cursos.nome'
        ]

        visualizacao = [
            'id', 'nome', 'profissao', 'nascimento',
            'sexo', 'peso', 'altura', 'nacionalidade',
            'id curso', 'nome curso'
        ]

        while True:
            for i, j in enumerate(visualizacao, start=1):
                print(f'{i} - {j}')

            escolha = int(input('Qual colunas você deseja ver? '))

            for i in range(len(colunas)):
                if escolha - 1 == i:
                    visualizacao.pop(i)
                    string = colunas.pop(i)
                    lista.append(string)
                    break

            continuar = int(input('''
Deseja adicionar mais uma coluna?
1 - Sim
2 - Não
'''))

            if continuar == 2:
                break

        lista = ','.join(lista)
        return lista

    def where(self):
        lista = ''
        criterios = []
        valores = []

        colunas = [
            'alunos.id', 'alunos.nome', 'alunos.profissao',
            'alunos.nascimento', 'alunos.sexo', 'alunos.peso',
            'alunos.altura', 'alunos.nacionalidade',
            'cursos.id', 'cursos.nome'
        ]

        visualizacao = [
            'id', 'nome', 'profissao', 'nascimento',
            'sexo', 'peso', 'altura', 'nacionalidade',
            'id curso', 'nome curso'
        ]

        lista_de_operadores = ['=', '>', '<']

        while True:
            lista = []

            for i, j in enumerate(visualizacao):
                print(f'{i+1} - {j}')

            escolha = int(input('Qual coluna você deseja utilizar como validação? '))

            for i in range(len(colunas)):
                if escolha - 1 == i:
                    visualizacao.pop(i)
                    string = colunas.pop(i)
                    criterios.append(string)

                    operador = int(input('''
Qual o critério:
1 - Igual
2 - Maior que
3 - Menor que
'''))

                    # Correção da questão 1
                    criterio = lista_de_operadores[operador - 1]
                    criterios.append(criterio)

                    valor_da_operacao = input('Qual o valor para comparação: ')

                    # Correção da questão 2
                    criterios.append('%s')
                    valores.append(valor_da_operacao)

                    break

            lista.append(' '.join(criterios))

            continuar = int(input('''
Deseja adicionar mais uma coluna?
1 - Sim
2 - Não
'''))

            if continuar == 1:
                escolha = int(input('''
Deseja utilizar qual critério:
1 - and
2 - or
'''))

                if escolha == 1:
                    criterios.append('and')
                else:
                    criterios.append('or')
            else:
                break

        lista = ' '.join(lista)
        return lista, valores

    def unir(self):
        visualizar = self.colunas()
        criterio, valores = self.where()

        query = f'''
        SELECT {visualizar}
        FROM alunos
        INNER JOIN cursos ON alunos.curso_id = cursos.id
        WHERE {criterio};
        '''

        return query, valores
