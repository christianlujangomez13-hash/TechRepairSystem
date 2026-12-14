class Login:

    def __init__(self):
        self.usuario = "admin"
        self.contrasena = "12345"

    def autenticar(self, usuario, contrasena):

        if usuario == self.usuario and contrasena == self.contrasena:
            return True

        return False
