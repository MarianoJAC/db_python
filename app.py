from tkinter import *
from tkinter import messagebox
import database

# ------------------ Configuración de la Raíz ------------------
raiz = Tk()
raiz.title("Aplicación CRUD")

# ------------------ Funciones de la Interfaz ------------------

def conexionBBDD():
    """Llama a la creación de la tabla y muestra mensajes de estado."""
    if database.crear_tabla():
        messagebox.showinfo("BBDD", "BBDD creada con éxito")
    else:
        messagebox.showwarning("¡Atención!", "La BBDD ya existe")

def salirAplicacion():
    """Pregunta al usuario si desea salir y cierra la app."""
    valor = messagebox.askquestion("Salir", "¿Deseas salir de la aplicación?")
    if valor == "yes":
        raiz.destroy()

def limpiarCampos():
    """Reinicia todos los campos de entrada de la interfaz."""
    miId.set("")
    miNombre.set("")
    miPass.set("")
    miApellido.set("")
    miDireccion.set("")
    textoComentario.delete(1.0, END)

def crear():
    """Recolecta datos de la UI e intenta insertar un nuevo registro."""
    datos = (miNombre.get(), miPass.get(), miApellido.get(), miDireccion.get(), textoComentario.get("1.0", END))
    if database.insertar_usuario(datos):
        messagebox.showinfo("BBDD", "Registro insertado con éxito")
    else:
        messagebox.showerror("Error", "No se pudo insertar el registro")

def leer():
    """Busca un usuario por ID y carga sus datos en la interfaz."""
    usuario = database.obtener_usuario(miId.get())
    
    if usuario:
        miId.set(usuario[0])
        miNombre.set(usuario[1])
        miPass.set(usuario[2])
        miApellido.set(usuario[3])
        miDireccion.set(usuario[4])
        textoComentario.delete(1.0, END)
        textoComentario.insert(1.0, usuario[5])
    else:
        messagebox.showwarning("BBDD", "Usuario no encontrado")

def Actualizar():
    """Recolecta datos y actualiza el registro correspondiente al ID actual."""
    datos = (miNombre.get(), miPass.get(), miApellido.get(), miDireccion.get(), textoComentario.get("1.0", END), miId.get())
    if database.actualizar_usuario(datos):
        messagebox.showinfo("BBDD", "Registro actualizado con éxito")
    else:
        messagebox.showerror("Error", "No se pudo actualizar el registro")

def eliminar():
    """Elimina el registro correspondiente al ID actual."""
    if database.eliminar_usuario(miId.get()):
        messagebox.showinfo("BBDD", "Borrado con éxito")
        limpiarCampos()
    else:
        messagebox.showerror("Error", "No se pudo eliminar el registro")

def avisoLicencia():
    """Muestra información sobre la licencia."""
    messagebox.showwarning("Licencia", "Open Source")

def infoAdicional():
    """Muestra información adicional del sistema."""
    messagebox.showinfo("Base de Datos", "Python + Sqlite3")

# ------------------ Barra de Menú ------------------
barraMenu = Menu(raiz)
raiz.config(menu=barraMenu, width=300, height=300)

bbddMenu = Menu(barraMenu, tearoff=0)
bbddMenu.add_command(label="Conectar", command=conexionBBDD)
bbddMenu.add_command(label="Salir", command=salirAplicacion)

borrarMenu = Menu(barraMenu, tearoff=0)
borrarMenu.add_command(label="Borrar campos", command=limpiarCampos)

crudMenu = Menu(barraMenu, tearoff=0)
crudMenu.add_command(label="Crear", command=crear)
crudMenu.add_command(label="Leer", command=leer)
crudMenu.add_command(label="Actualizar", command=Actualizar)
crudMenu.add_command(label="Borrar", command=eliminar)

ayudaMenu = Menu(barraMenu, tearoff=0)
ayudaMenu.add_command(label="Licencia", command=avisoLicencia)
ayudaMenu.add_command(label="Acerca de...", command=infoAdicional)

barraMenu.add_cascade(label="BBDD", menu=bbddMenu)
barraMenu.add_cascade(label="Borrar", menu=borrarMenu)
barraMenu.add_cascade(label="CRUD", menu=crudMenu)
barraMenu.add_cascade(label="Ayuda", menu=ayudaMenu)

# ------------------ Variables de los Campos ------------------
miId = StringVar()
miNombre = StringVar()
miApellido = StringVar()
miPass = StringVar()
miDireccion = StringVar()

# ------------------ Frame de Campos de Entrada ------------------
miFrame = Frame(raiz)
miFrame.pack()

cuadroId = Entry(miFrame, textvariable=miId)
cuadroId.grid(row=0, column=1, padx=10, pady=10)

cuadroNombre = Entry(miFrame, textvariable=miNombre)
cuadroNombre.grid(row=1, column=1, padx=10, pady=10)
cuadroNombre.config(fg="black", justify="left")

cuadroPass = Entry(miFrame, textvariable=miPass)
cuadroPass.grid(row=2, column=1, padx=10, pady=10)
cuadroPass.config(show="*")

cuadroApellido = Entry(miFrame, textvariable=miApellido)
cuadroApellido.grid(row=3, column=1, padx=10, pady=10)

cuadroDireccion = Entry(miFrame, textvariable=miDireccion)
cuadroDireccion.grid(row=4, column=1, padx=10, pady=10)

textoComentario = Text(miFrame, width=16, height=5)
textoComentario.grid(row=5, column=1, padx=10, pady=10)
scrollVert = Scrollbar(miFrame, command=textoComentario.yview)
scrollVert.grid(row=5, column=2, sticky="nsew")
textoComentario.config(yscrollcommand=scrollVert.set)

# ------------------ Etiquetas (Labels) ------------------
idLabel = Label(miFrame, text="Id:")
idLabel.grid(row=0, column=0, sticky="e", padx=10, pady=10)

nombreLabel = Label(miFrame, text="Nombre:")
nombreLabel.grid(row=1, column=0, sticky="e", padx=10, pady=10)

passLabel = Label(miFrame, text="Password:")
passLabel.grid(row=2, column=0, sticky="e", padx=10, pady=10)

apellidoLabel = Label(miFrame, text="Apellido:")
apellidoLabel.grid(row=3, column=0, sticky="e", padx=10, pady=10)

direccionLabel = Label(miFrame, text="Dirección:")
direccionLabel.grid(row=4, column=0, sticky="e", padx=10, pady=10)

comentarioLabel = Label(miFrame, text="Comentario:")
comentarioLabel.grid(row=5, column=0, sticky="e", padx=10, pady=10)

# ------------------ Frame de Botones ------------------
miFrame2 = Frame(raiz)
miFrame2.pack()

botonCrear = Button(miFrame2, text="Crear", command=crear)
botonCrear.grid(row=0, column=0, sticky="e", pady=10, padx=10)

botonLeer = Button(miFrame2, text="Leer", command=leer)
botonLeer.grid(row=0, column=1, sticky="e", pady=10, padx=10)

botonActualizar = Button(miFrame2, text="Actualizar", command=Actualizar)
botonActualizar.grid(row=0, column=2, sticky="e", pady=10, padx=10)

botonBorrar = Button(miFrame2, text="Borrar", command=eliminar)
botonBorrar.grid(row=0, column=3, sticky="e", pady=10, padx=10)

raiz.mainloop()
