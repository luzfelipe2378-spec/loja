if 'lista_funcionarios' not in locals():
            lista_funcionarios = []
class Loja:
    def __init__ (self, nome, endereco, telefone, horario_de_funcionamento):
        self.nome = nome
        self.endereco = endereco
        self.telefone = telefone
        self.horario_de_funcionamento = horario_de_funcionamento

    def exibir_loja (self):
        print(f'Nome da loja: {self.nome}')
        print(f'Endereço: {self.endereco}')
        print(f'Telefone: {self.telefone}')
        print(f'Horário de funcionamento: {self.horario_de_funcionamento}')

    def lista_de_funcionarios (self):
          print('\n---lista de funcionários---')
          for funcionario in lista_funcionarios:
                if len(lista_funcionarios) != 0:
                      print(funcionario)
                else: 
                    print('\nLista de Funcionários está Vazia')

    def novo_funcionario (self, nome_funcionario, telefone_funcionario, cargo_funcionario):
          funcionario = {f'Nome: {nome_funcionario}, Telefone: {telefone_funcionario}, Cargo: {cargo_funcionario}' }
          lista_funcionarios.append(funcionario)
          
    def remover_funcionario(self, nome_funcionario_alvo, cargo_funcionario_alvo):
          pass
    
loja1 = Loja('Loja de Roupas', 'Rua das Flores, 123', '(11) 98765-4321', 'Segunda a Sexta: 7h às 12:30 e 13:30 às 20h')
loja1.exibir_loja()
loja1.lista_de_funcionarios()
loja1.novo_funcionario('Júlia','(88)9813-8221', 'Atendente')
loja1.novo_funcionario('Ana', '(88)98134-5083', 'Fisioterapeuta')
loja1.novo_funcionario('Mônica', '(88)98147-6982', 'Gerente')
loja1.lista_de_funcionarios()
