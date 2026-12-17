
from compiler.symbol_table import SymbolTable

tabela = SymbolTable()

# Declarando variáveis no escopo principal
tabela.declare("nota", "float", 1)
tabela.declare("aluno", "string", 2)

print("Nota:", tabela.lookup("nota"))
print("Aluno:", tabela.lookup("aluno"))

# Criando um novo escopo
tabela.enter_scope()

tabela.declare("contador", "int", 5)

print("Contador:", tabela.lookup("contador"))
print("Nota dentro do bloco:", tabela.lookup("nota"))

# Encerrando o escopo
tabela.exit_scope()

print("Contador após sair do bloco:", tabela.lookup("contador"))
