
class SymbolTable:

    def __init__(self):
        self.scopes = [{}]

    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        if len(self.scopes) > 1:
            self.scopes.pop()

    def declare(self, name, var_type, line):
        escopo_atual = self.scopes[-1]

        if name in escopo_atual:
            return False

        escopo_atual[name] = {
            "type": var_type,
            "line": line
        }

        return True

    def lookup(self, name):
        for escopo in reversed(self.scopes):
            if name in escopo:
                return escopo[name]

        return None
