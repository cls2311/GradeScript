
class Environment:

    def __init__(self):
        self.scopes = [{}]

    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        if len(self.scopes) > 1:
            self.scopes.pop()

    def declare(self, name, value):
        self.scopes[-1][name] = value

    def assign(self, name, value):
        for scope in reversed(self.scopes):
            if name in scope:
                scope[name] = value
                return True

        return False

    def get(self, name):
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]

        raise NameError(
            f"Variável '{name}' não encontrada."
        )
