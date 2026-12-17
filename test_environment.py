
from compiler.environment import Environment

ambiente = Environment()

# Criando variáveis
ambiente.declare("nota", 8.5)
ambiente.declare("idade", 20)

print("Nota:", ambiente.get("nota"))
print("Idade:", ambiente.get("idade"))

# Atualizando uma variável
ambiente.assign("nota", 9.0)

print("Nota atualizada:", ambiente.get("nota"))

# Criando um novo escopo
ambiente.enter_scope()

ambiente.declare("contador", 3)

print("Contador:", ambiente.get("contador"))
print("Nota dentro do bloco:", ambiente.get("nota"))

# Encerrando o escopo
ambiente.exit_scope()

try:
    print(ambiente.get("contador"))
except NameError as erro:
    print(erro)
