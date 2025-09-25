class AuthStub:
    def __init__(self):
        # usuarios válidos simulados
        self.usuarios_validos = [1, 2, 3]

    def autorizar_usuario(self, usuario_id):
        return usuario_id in self.usuarios_validos

