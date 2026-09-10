print("Bienvenido al sistema de gestión de contraseñas.")

contraseña = input("¡Creatu nueva contraseña!:")

if len(contraseña) < 6:
    print("La contraseña es demasiado corta.Debe tener al menos 6 caracteres.")
elif contraseña == "123456" or contraseña == "password" or contraseña == "qwerty":
    print("La contraseña es demasiado común. Por favor, elige una contraseña más segura.")
else:
    print("Contraseña creada con éxito.")