class Carro:
    def__init__(self, marca, modelo, placa, valor_diaria)
       self.marca = marca 
       self.modelo = modelo
       self.placa = placa 
       self.valor_diaria = 250
       self.disponivel = True 
    
    def exibir(self):
        print(f"Carro{self.marca}-{self.tipo}-{self.placa}-{self.valor_diaria}-{self.disponivel}-{self.quilometragem}")

    def alugar(self):
        if (self.disponivel == True):
            self.disponivel = False
            print("Carro alugado com sucesso!!")
        else:
            print("O Carro ja esta alugado")

    def devolver(self ,nova_quilometragem):
        if(self.disponivel == False):
            if(nova_quilometragem >= self.quilometragem)
                print("Carro liberado com sucesso!!")
                self.disponivel = True
            else:
                print("Não pode estar menor que zero")
        else:
            print("O Carro esta livre")
       


        
