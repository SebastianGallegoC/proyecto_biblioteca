class BibliotecaSistema:
    def __init__(self, database, auth):
        self.database = database
        self.auth = auth

    def prestar_libro(self, usuario_id, libro_id):
        if not self.auth.autorizar_usuario(usuario_id):
            return "Usuario no autorizado"

        if not self.database.libro_existe(libro_id):
            return "Libro no disponible"

        if not self.database.libro_disponible(libro_id):
            return "El libro ya fue prestado"

        self.database.marcar_prestado(libro_id, usuario_id)
        return "Préstamo exitoso"
