
class Crud:
    def __init__(self):
        self.tabela = ''
        self.colunas_tabela = []
        self.visualizacao_tabela = []

    def escolher_tabela(self):
        op = int(input('''Qual tabela deseja consultar?
1 - Alunos
2 - Cursos
Escolha: '''))

        if op == 1:
            self.tabela = 'alunos'
            self.colunas_tabela = [
                'alunos.id', 'alunos.nome', 'alunos.profissao',
                'alunos.nascimento', 'alunos.sexo', 'alunos.peso',
                'alunos.altura', 'alunos.nacionalidade'
            ]
            self.visualizacao_tabela = [
                'id', 'nome', 'profissao', 'nascimento',
                'sexo', 'peso', 'altura', 'nacionalidade'
            ]

        else:
            self.tabela = 'cursos'
            self.colunas_tabela = [
                'cursos.idcurso', 'cursos.nome', 'cursos.descricao',
                'cursos.carga', 'cursos.totaulas', 'cursos.ano'
            ]
            self.visualizacao_tabela = [
                'idcurso', 'nome', 'descricao',
                'carga', 'totaulas', 'ano'
            ]

    def colunas(self):
        lista = []
        colunas = self.colunas_tabela.copy()
        visualizacao = self.visualizacao_tabela.copy()

        while True:
            for i, j in enumerate(visualizacao, start=1):
                print(f'{i} - {j}')

            escolha = int(input('Qual coluna deseja visualizar? '))

            if 1 <= escolha <= len(colunas):
                string = colunas.pop(escolha - 1)
                visualizacao.pop(escolha - 1)
                lista.append(string)
            else:
                print('Opção inválida!')
                continue

            continuar = int(input('''Deseja adicionar mais uma coluna?
1 - Sim
2 - Não
Escolha: '''))

            if continuar == 2:
                break

        lista = ', '.join(lista)
        return lista

    def where(self):
        criterios = []
        colunas = self.colunas_tabela.copy()
        visualizacao = self.visualizacao_tabela.copy()

        lista_de_operadores = ['=', '>', '<']

        while True:
            for i, j in enumerate(visualizacao, start=1):
                print(f'{i} - {j}')

            escolha = int(input('Qual coluna deseja utilizar como validação? '))

            if escolha < 1 or escolha > len(colunas):
                print('Opção inválida!')
                continue

            coluna = colunas[escolha - 1]

            operador = int(input('''Qual o critério:
1 - Igual
2 - Maior que
3 - Menor que
Escolha: '''))

            criterio = lista_de_operadores[operador - 1]

            valor_da_operacao = input('Qual o valor para comparação: ')

            criterios.append(
                f'{coluna} {criterio} "{valor_da_operacao}"'
            )

            continuar = int(input('''Deseja adicionar mais uma condição?
1 - Sim
2 - Não
Escolha: '''))

            if continuar == 2:
                break

            escolha = int(input('''Deseja utilizar qual ligação?
1 - AND
2 - OR
Escolha: '''))

            if escolha == 1:
                criterios.append('AND')
            else:
                criterios.append('OR')

        lista = ' '.join(criterios)
        return lista

    def unir(self):
        self.escolher_tabela()

        visualizar = self.colunas()
        criterio = self.where()

        query = f'SELECT {visualizar} FROM {self.tabela} WHERE {criterio};'

        return query
