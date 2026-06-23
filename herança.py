class Animal:
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade

    def apresentar(self):
        print("Olá, meu nome é %s , tenho %d anos" % (self.__nome, self.__idade))

    def get_nome(self):
        return self.__nome
    
    def get_idade(self):
        return self.__idade
    
    def set_nome(self,nome):
        self.__nome = nome

    def set_idade(self,idade):
        self.__idade = idade



#Classes filhas

class Cachorro(Animal):
    def __init__(self, nome, idade , raca):
        super().__init__(nome, idade)
        self.__raca = raca

    def latir(self):
        print("Au au")

    def get_raca(self):
        return self.__raca

    def set_raca(self,raca):
        self.__raca = raca

    def get_cor(self):
        return self.__cor
    
    def set_cor(self,cor):
        self.__cor = cor



class Gato(Animal):
    def __init__(self,nome,idade,cor):
        super().__init__(nome,idade)
        self.__cor = cor

    def miar(self):
        print("Miau")

    def get_cor(self):
        print (self.__cor)
    
    def set_cor(self,cor):
        self.__cor = cor

class Porco(Animal):
    def __init__(self, nome, idade,cor):
        super().__init__(nome, idade)
        self.__cor = cor

    def ronco(self):
        print("Oinc oinc")
    
    def get_cor(self):
        print (self.__cor)
    
    def set_cor(self,cor):
        self.__cor = cor




class Veiculo:
    def __init__(self, marca, ano):
        self.__marca = marca
        self.__ano = ano

    def apresentar(self):
        print("Olá, a marca do meu veículo é %s e foi fabricado em %d" % (self.__marca, self.__ano))

    def get_marca(self):
        return self.__marca

    def get_ano(self):
        return self.__ano

    def set_marca(self, marca):
        self.__marca = marca

    def set_ano(self, ano):
        self.__ano = ano

class Carro(Veiculo):
    def __init__(self, marca, ano, modelo):
        super().__init__(marca, ano)
        self.__modelo = modelo

    def get_modelo(self):
        return self.__modelo

    def set_modelo(self, modelo):
        self.__modelo = modelo



c1 = Cachorro("Rex",3, "vira lata")
g1 = Gato("Mimi",2,"Branco")
p1 = Porco("Torresmao", 1, "Marrom")
v1 = Carro("Honda", 2006, "Titan")


c1.apresentar()
c1.latir()
c1.get_raca()

g1.apresentar()
g1.miar()
g1.get_cor()

p1.apresentar()
p1.ronco()
p1.get_cor()

v1.apresentar()