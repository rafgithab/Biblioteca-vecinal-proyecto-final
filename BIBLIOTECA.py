# biblioteca.py
# Proyecto 2: Biblioteca Vecinal "Lectura para Todos"
# DUOC UC - Programación I - 2025
# Profesor: Hernán Saavedra
# MEJORA: Registro obligatorio de socios con RUT

import csv
import os
from datetime import datetime

# ====================== CONFIGURACIÓN ======================
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

LIBROS_FILE = os.path.join(DATA_DIR, "libros.csv")
PRESTAMOS_FILE = os.path.join(DATA_DIR, "prestamos.csv")
SOCIOS_FILE = os.path.join(DATA_DIR, "socios.csv")

CAMPOS_LIBROS = ["id", "titulo", "autor", "anio", "stock"]
CAMPOS_PRESTAMOS = ["id", "libro_id", "socio_rut", "socio_nombre", "fecha_prestamo", "fecha_devolucion"]
CAMPOS_SOCIOS = ["id", "rut", "nombre"]

# ====================== CSV ======================
def cargar_csv(archivo, campos):
    datos = []
    if os.path.exists(archivo):
        try:
            with open(archivo, newline="", encoding="utf-8") as f:
                lector = csv.DictReader(f)
                if lector.fieldnames == campos:
                    for fila in lector:
                        datos.append(fila)
        except:
            pass
    return datos

def guardar_csv(archivo, datos, campos):
    try:
        with open(archivo, "w", newline="", encoding="utf-8") as f:
            escritor = csv.DictWriter(f, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(datos)
    except:
        pass

# ====================== VALIDACIONES ======================
def validar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except:
            print("Error: Ingresa un número.")

def validar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: No puede estar vacío.")

def validar_rut(rut):
    rut = rut.strip().replace(".", "").replace("-", "")
    if len(rut) < 8 or len(rut) > 9:
        return False
    try:
        int(rut[:-1])
    except:
        return False
    return True

# ====================== SOCIOS ======================
def cargar_socios():
    return cargar_csv(SOCIOS_FILE, CAMPOS_SOCIOS)

def guardar_socios(socios):
    guardar_csv(SOCIOS_FILE, socios, CAMPOS_SOCIOS)

def generar_id_socio(socios):
    return str(max([int(s["id"]) for s in socios], default=0) + 1)

def existe_socio(socios, rut):
    rut_clean = rut.replace(".", "").replace("-", "")
    for s in socios:
        if s["rut"].replace(".", "").replace("-", "") == rut_clean:
            return s
    return None

def registrar_socio(socios):
    print("\n" + "="*40)
    print(" REGISTRAR SOCIO (OBLIGATORIO)")
    print("="*40)
    while True:
        rut = input("RUT (ej: 12.345.678-9): ").strip()
        if not validar_rut(rut):
            print("RUT inválido. Formato: 12345678-9")
            continue
        if existe_socio(socios, rut):
            print("Este RUT ya está registrado.")
            continue
        break
    
    nombre = validar_texto("Nombre completo: ")
    socio = {"id": generar_id_socio(socios), "rut": rut, "nombre": nombre}
    socios.append(socio)
    print(f"¡BIENVENIDO/A, {nombre}! Ya puedes usar la biblioteca.")
    return True

def listar_socios(socios):
    if not socios:
        print("\nNo hay socios registrados.")
        return
    print("\n{:<5} {:<15} {:<25}".format("ID", "RUT", "Nombre"))
    print("-" * 50)
    for s in socios:
        print(f"{s['id']:<5} {s['rut']:<15} {s['nombre']:<25}")

# ====================== LIBROS ======================
def cargar_libros():
    return cargar_csv(LIBROS_FILE, CAMPOS_LIBROS)

def guardar_libros(libros):
    guardar_csv(LIBROS_FILE, libros, CAMPOS_LIBROS)

def generar_id_libro(libros):
    return str(max([int(l["id"]) for l in libros], default=0) + 1)

def existe_libro(libros, titulo, autor):
    for l in libros:
        if l["titulo"].lower() == titulo.lower() and l["autor"].lower() == autor.lower():
            return True
    return False

def agregar_libro(libros):
    print("\n--- AGREGAR LIBRO ---")
    titulo = validar_texto("Título: ")
    autor = validar_texto("Autor: ")
    if existe_libro(libros, titulo, autor):
        print("Ya existe este libro.")
        return False
    anio = validar_entero("Año: ")
    stock = validar_entero("Stock: ")
    libro = {"id": generar_id_libro(libros), "titulo": titulo, "autor": autor, "anio": str(anio), "stock": str(stock)}
    libros.append(libro)
    print("Libro agregado.")
    return True

def listar_libros(libros):
    if not libros:
        print("\nNo hay libros.")
        return
    print("\n{:<5} {:<25} {:<20} {:<6} {:<6}".format("ID", "Título", "Autor", "Año", "Stock"))
    print("-" * 70)
    for l in libros:
        print(f"{l['id']:<5} {l['titulo']:<25} {l['autor']:<20} {l['anio']:<6} {l['stock']:<6}")

def buscar_libro_por_id(libros, id_libro):
    for l in libros:
        if l["id"] == id_libro:
            return l
    return None

# ====================== PRÉSTAMOS ======================
def cargar_prestamos():
    return cargar_csv(PRESTAMOS_FILE, CAMPOS_PRESTAMOS)

def guardar_prestamos(prestamos):
    guardar_csv(PRESTAMOS_FILE, prestamos, CAMPOS_PRESTAMOS)

def generar_id_prestamo(prestamos):
    return str(max([int(p["id"]) for p in prestamos], default=0) + 1)

def prestar_libro(libros, prestamos, socios):
    if not socios:
        print("Primero debes registrarte como socio (opción 1).")
        return False
    
    listar_libros(libros)
    if not libros:
        return False
    
    id_libro = input("\nID del libro: ").strip()
    libro = buscar_libro_por_id(libros, id_libro)
    if not libro or int(libro["stock"]) <= 0:
        print("Libro no disponible.")
        return False
    
    print("\n--- TUS DATOS ---")
    listar_socios(socios)
    rut = input("\nConfirma tu RUT: ").strip()
    socio = existe_socio(socios, rut)
    if not socio:
        print("RUT no encontrado. Regístrate primero.")
        return False
    
    prestamo = {
        "id": generar_id_prestamo(prestamos),
        "libro_id": id_libro,
        "socio_rut": socio["rut"],
        "socio_nombre": socio["nombre"],
        "fecha_prestamo": datetime.now().strftime("%Y-%m-%d"),
        "fecha_devolucion": ""
    }
    prestamos.append(prestamo)
    libro["stock"] = str(int(libro["stock"]) - 1)
    print(f"¡Préstamo exitoso, {socio['nombre']}! Devuelve antes de 15 días.")
    return True

def devolver_libro(libros, prestamos):
    print("\n--- TUS PRÉSTAMOS ---")
    activos = [p for p in prestamos if not p["fecha_devolucion"]]
    if not activos:
        print("No tienes préstamos.")
        return False
    for p in activos:
        libro = buscar_libro_por_id(libros, p["libro_id"])
        print(f"ID: {p['id']} | {libro['titulo']} | Prestado: {p['fecha_prestamo']}")
    
    id_p = input("\nID del préstamo a devolver: ").strip()
    for p in prestamos:
        if p["id"] == id_p and not p["fecha_devolucion"]:
            p["fecha_devolucion"] = datetime.now().strftime("%Y-%m-%d")
            libro = buscar_libro_por_id(libros, p["libro_id"])
            libro["stock"] = str(int(libro["stock"]) + 1)
            print("¡Libro devuelto! Gracias por cuidar la biblioteca.")
            return True
    print("Préstamo no encontrado.")
    return False

# ====================== REPORTE ======================
def reporte_top(libros, prestamos):
    completados = [p for p in prestamos if p["fecha_devolucion"]]
    if not completados:
        print("No hay datos.")
        return
    conteo = {}
    for p in completados:
        conteo[p["libro_id"]] = conteo.get(p["libro_id"], 0) + 1
    top = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:3]
    print("\nTOP 3 LIBROS MÁS LEÍDOS")
    for libro_id, veces in top:
        libro = buscar_libro_por_id(libros, libro_id)
        print(f"• {libro['titulo']} - {veces} veces")
    
# ====================== MENÚ ======================
def menu():
    socios = cargar_socios()
    libros = cargar_libros()
    prestamos = cargar_prestamos()
    
    print("="*50)
    print(" BIBLIOTECA VECINAL - LECTURA PARA TODOS")
    print("="*50)
    
    while True:
        print("\n1. Registrarme como socio (PRIMERO HAZ ESTO)")
        print("2. Prestar un libro")
        print("3. Devolver un libro")
        print("4. Ver mis préstamos")
        print("5. Agregar libro (admin)")
        print("6. Listar libros")
        print("7. Top 3 libros más prestados")
        print("8. Salir")
        print("-"*50)
        
        op = input("Opción: ").strip()
        
        if op == "1":
            if registrar_socio(socios):
                guardar_socios(socios)
        elif op == "2":
            if prestar_libro(libros, prestamos, socios):
                guardar_libros(libros)
                guardar_prestamos(prestamos)
        elif op == "3":
            if devolver_libro(libros, prestamos):
                guardar_libros(libros)
                guardar_prestamos(prestamos)
        elif op == "4":
            devolver_libro(libros, prestamos)  # reutilizo para mostrar
        elif op == "5":
            if agregar_libro(libros):
                guardar_libros(libros)
        elif op == "6":
            listar_libros(libros)
        elif op == "7":
            reporte_top(libros, prestamos)
        elif op == "8":
            print("¡Gracias por leer!")
            break
        else:
            print("Opción inválida.")
        
        input("\nEnter para continuar...")

if __name__ == "__main__":
    menu()


































