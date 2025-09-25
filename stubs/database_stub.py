class DatabaseStub:
    def __init__(self):
        self.libros = {
            1: {"titulo": "Cien años de soledad", "disponible": True},
            2: {"titulo": "El principito", "disponible": True},
            3: {"titulo": "1984", "disponible": True},
        }

    def libro_existe(self, libro_id):
        return libro_id in self.libros

    def libro_disponible(self, libro_id):
        return self.libros.get(libro_id, {}).get("disponible", False)

    def marcar_prestado(self, libro_id, usuario_id):
        if libro_id in self.libros:
            self.libros[libro_id]["disponible"] = False
