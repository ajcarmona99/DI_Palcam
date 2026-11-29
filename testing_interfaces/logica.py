def validar_login(usuario, password):

    if not usuario or not password:
        return "Los campos son obligatorios"

    if usuario == "admin" and password == "1234":
        return "Acceso permitido"

    return "Credenciales incorrectas"

# No se debe de mezcar toda la lógica de negocio con el código de la interfaz gráfica.
# De esta manera, podremos comprobar el funcionamiento de la aplicación sin necesidaes de crear una ventana.