"""
Script para crear la base de datos directamente en SQL Server
Con verificación de conexión y ejecución paso a paso
"""
import pyodbc
import os
import sys
from pathlib import Path

def obtener_drivers_disponibles():
    """Lista los drivers ODBC disponibles"""
    drivers = [x for x in pyodbc.drivers()]
    print("Drivers ODBC disponibles:")
    for driver in drivers:
        print(f"  - {driver}")
    print()
    return drivers

def conectar_sql_server(server, database='master', use_windows_auth=True, username='', password=''):
    """Intenta conectar a SQL Server"""
    
    drivers = obtener_drivers_disponibles()
    
    # Priorizar ODBC Driver 17, luego 18, luego otros
    driver_options = [
        'ODBC Driver 17 for SQL Server',
        'ODBC Driver 18 for SQL Server',
        'SQL Server Native Client 11.0',
        'SQL Server',
    ]
    
    driver = None
    for d in driver_options:
        if d in drivers:
            driver = d
            break
    
    if not driver:
        print("ERROR: No se encontró ningún driver ODBC para SQL Server")
        print("Instala: ODBC Driver 17 for SQL Server")
        return None, None
    
    print(f"Usando driver: {driver}\n")
    
    # Construir connection string
    if use_windows_auth:
        connection_string = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"Trusted_Connection=yes;"
            f"TrustServerCertificate=yes;"
        )
    else:
        connection_string = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"UID={username};"
            f"PWD={password};"
            f"TrustServerCertificate=yes;"
        )
    
    try:
        print(f"Intentando conectar a: {server}")
        print(f"Base de datos: {database}")
        print(f"Autenticación: {'Windows' if use_windows_auth else 'SQL Server'}\n")
        
        conn = pyodbc.connect(connection_string, timeout=10)
        cursor = conn.cursor()
        
        # Verificar conexión ejecutando una consulta
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        print(f"✓ Conexión exitosa!")
        print(f"  Versión SQL Server: {version.split(chr(10))[0]}\n")
        
        # Obtener nombre de la instancia
        cursor.execute("SELECT @@SERVERNAME")
        server_name = cursor.fetchone()[0]
        print(f"  Nombre del servidor: {server_name}")
        
        # Listar bases de datos existentes
        cursor.execute("SELECT name FROM sys.databases ORDER BY name")
        databases = [row[0] for row in cursor.fetchall()]
        print(f"  Bases de datos existentes: {', '.join(databases)}\n")
        
        return conn, cursor
        
    except pyodbc.Error as e:
        print(f"✗ Error de conexión: {str(e)}\n")
        return None, None

def ejecutar_comando_sql(cursor, conn, comando, descripcion):
    """Ejecuta un comando SQL y maneja errores"""
    try:
        cursor.execute(comando)
        conn.commit()
        print(f"  ✓ {descripcion}")
        return True
    except pyodbc.Error as e:
        error_msg = str(e)
        # Algunos errores son esperados (ya existe)
        if 'already exists' in error_msg.lower() or 'ya existe' in error_msg.lower():
            print(f"  ⚠ {descripcion} (ya existe)")
            return True
        else:
            print(f"  ✗ Error en {descripcion}: {error_msg[:100]}")
            return False

def crear_base_datos():
    """Crea la base de datos y todas las tablas"""
    
    print("=" * 70)
    print("  CREACIÓN DE BASE DE DATOS - TIENDA ONLINE")
    print("=" * 70)
    print()
    
    # Configuración
    server = os.getenv('DB_HOST', 'localhost')
    username = os.getenv('DB_USER', 'sa')
    password = os.getenv('DB_PASSWORD', '')
    
    # Intentar con autenticación de Windows primero
    print("Paso 1: Conectando a SQL Server...")
    conn, cursor = conectar_sql_server(server, 'master', use_windows_auth=True)
    
    if not conn:
        # Si falla, intentar con autenticación SQL
        if not password:
            print("\nLa autenticación de Windows falló.")
            print("Configura la contraseña en las variables de entorno:")
            print("  set DB_PASSWORD=tu_contraseña")
            print("\nO ejecuta este script y se te pedirá la contraseña.")
            password = input(f"Ingresa la contraseña para '{username}': ")
        
        print("\nIntentando con autenticación SQL Server...")
        conn, cursor = conectar_sql_server(server, 'master', use_windows_auth=False, 
                                          username=username, password=password)
    
    if not conn:
        print("\n✗ No se pudo conectar a SQL Server")
        print("\nVerifica:")
        print("  1. Que SQL Server esté ejecutándose")
        print("  2. Que el servidor sea correcto (actual: {})".format(server))
        print("  3. Que tengas permisos para crear bases de datos")
        return False
    
    print("\n" + "=" * 70)
    print("Paso 2: Creando base de datos DB_TiendaOnline...")
    print("=" * 70)
    
    # Verificar si la base de datos ya existe
    cursor.execute("SELECT name FROM sys.databases WHERE name = 'DB_TiendaOnline'")
    existe = cursor.fetchone()
    
    if existe:
        print("  ⚠ La base de datos DB_TiendaOnline ya existe")
        respuesta = input("  ¿Deseas eliminarla y recrearla? (s/n): ")
        if respuesta.lower() == 's':
            # Cerrar conexiones a la base de datos
            try:
                cursor.execute("ALTER DATABASE DB_TiendaOnline SET SINGLE_USER WITH ROLLBACK IMMEDIATE")
                conn.commit()
                cursor.execute("DROP DATABASE DB_TiendaOnline")
                conn.commit()
                print("  ✓ Base de datos eliminada")
            except Exception as e:
                print(f"  ⚠ Error al eliminar: {str(e)[:80]}")
        else:
            print("  Continuando con la base de datos existente...")
    else:
        # Crear la base de datos - IMPORTANTE: No usar transacciones con CREATE DATABASE
        print("  Creando base de datos DB_TiendaOnline...")
        try:
            # CREATE DATABASE no puede estar en una transacción
            conn.autocommit = True
            cursor.execute("CREATE DATABASE DB_TiendaOnline")
            conn.autocommit = False
            print("  ✓ Base de datos DB_TiendaOnline creada exitosamente")
            
            # Verificar que se creó
            cursor.execute("SELECT name FROM sys.databases WHERE name = 'DB_TiendaOnline'")
            if cursor.fetchone():
                print("  ✓ Verificación: Base de datos existe en SQL Server")
            else:
                print("  ✗ ERROR: La base de datos no aparece después de crearla")
                return False
                
        except pyodbc.Error as e:
            print(f"  ✗ Error creando base de datos: {str(e)[:100]}")
            return False
    
    # Cambiar a la nueva base de datos
    print("\n" + "=" * 70)
    print("Paso 3: Conectando a DB_TiendaOnline...")
    print("=" * 70)
    
    conn.close()
    
    # Reconectar a la nueva base de datos
    conn, cursor = conectar_sql_server(server, 'DB_TiendaOnline', use_windows_auth=True)
    if not conn and password:
        conn, cursor = conectar_sql_server(server, 'DB_TiendaOnline', use_windows_auth=False,
                                          username=username, password=password)
    
    if not conn:
        print("✗ No se pudo conectar a DB_TiendaOnline")
        return False
    
    print("\n" + "=" * 70)
    print("Paso 4: Creando esquema SC_TiendaOline...")
    print("=" * 70)
    
    comando = """
    IF NOT EXISTS (SELECT * FROM sys.schemas WHERE name = 'SC_TiendaOline')
    BEGIN
        EXEC('CREATE SCHEMA SC_TiendaOline')
    END
    """
    ejecutar_comando_sql(cursor, conn, comando, "Esquema SC_TiendaOline")
    
    # Leer el script SQL para las tablas
    script_path = Path(__file__).parent / 'scripts' / 'crear_bd_tienda_online.sql'
    
    if not script_path.exists():
        print(f"\n✗ No se encontró el archivo: {script_path}")
        return False
    
    with open(script_path, 'r', encoding='utf-8') as f:
        script = f.read()
    
    # Extraer solo los comandos CREATE TABLE
    print("\n" + "=" * 70)
    print("Paso 5: Creando tablas...")
    print("=" * 70)
    
    comandos_tablas = []
    for cmd in script.split('GO'):
        cmd = cmd.strip()
        if 'CREATE TABLE' in cmd.upper() and 'SC_TiendaOline' in cmd:
            comandos_tablas.append(cmd)
    
    tablas = {
        'T_Usuario': 'Tabla de usuarios',
        'T_Direccion': 'Tabla de direcciones',
        'T_Producto': 'Tabla de productos',
        'T_Carrito': 'Tabla de carrito',
        'T_Pedido': 'Tabla de pedidos',
    }
    
    for tabla, descripcion in tablas.items():
        # Buscar el comando CREATE TABLE correspondiente
        comando = None
        for cmd in comandos_tablas:
            if f'SC_TiendaOline.{tabla}' in cmd or f'SC_TiendaOline.T_{tabla.split("_")[1]}' in cmd:
                comando = cmd
                break
        
        if comando:
            # Limpiar el comando (remover IF NOT EXISTS wrapper si existe)
            if 'IF NOT EXISTS' in comando.upper():
                # Extraer solo el CREATE TABLE
                start = comando.upper().find('CREATE TABLE')
                end = comando.rfind(')') + 1
                if start != -1 and end > start:
                    comando = comando[start:end+1]
            
            ejecutar_comando_sql(cursor, conn, comando, descripcion)
        else:
            print(f"  ⚠ No se encontró comando para {tabla}")
    
    # Insertar productos de ejemplo
    print("\n" + "=" * 70)
    print("Paso 6: Insertando productos de ejemplo...")
    print("=" * 70)
    
    cursor.execute("SELECT COUNT(*) FROM SC_TiendaOline.T_Producto")
    count = cursor.fetchone()[0]
    
    if count == 0:
        productos = [
            ("Refrigerador Samsung 500L", "Refrigerador de dos puertas con tecnología No Frost", "refrigeradores", 450000.00, 10, "REF-SAM-500"),
            ("Lavadora LG 15kg", "Lavadora de carga frontal con tecnología TurboWash", "lavadoras", 350000.00, 8, "LAV-LG-15"),
            ("Microondas Panasonic 30L", "Microondas con función de convección y grill", "microondas", 85000.00, 15, "MIC-PAN-30"),
            ("Horno Eléctrico Mabe", "Horno eléctrico empotrable con autolimpieza", "hornos", 180000.00, 5, "HOR-MAB-60"),
            ("Licuadora Oster 10 Velocidades", "Licuadora profesional con vaso de vidrio", "licuadoras", 45000.00, 20, "LIC-OST-10"),
            ("Aspiradora Dyson V11", "Aspiradora inalámbrica con tecnología ciclónica", "aspiradoras", 320000.00, 6, "ASP-DYS-V11"),
            ("Aire Acondicionado Split 12000 BTU", "Aire acondicionado split inverter con WiFi", "aire_acondicionado", 280000.00, 12, "AIR-SPL-12"),
            ("Secadora Whirlpool 8kg", "Secadora de ropa con sensor de humedad", "secadoras", 220000.00, 7, "SEC-WHI-8"),
        ]
        
        for nombre, desc, cat, precio, stock, codigo in productos:
            try:
                cursor.execute("""
                    INSERT INTO SC_TiendaOline.T_Producto 
                    (nombre_producto, descripcion_producto, categoria_producto, precio_producto, stock_producto, codigo_producto)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, nombre, desc, cat, precio, stock, codigo)
                conn.commit()
            except Exception as e:
                print(f"  ⚠ Error insertando {nombre}: {str(e)[:50]}")
        
        print(f"  ✓ {len(productos)} productos insertados")
    else:
        print(f"  ⚠ Ya existen {count} productos en la base de datos")
    
    # Verificar creación
    print("\n" + "=" * 70)
    print("Paso 7: Verificando creación...")
    print("=" * 70)
    
    cursor.execute("""
        SELECT 
            t.name AS tabla,
            s.name AS esquema
        FROM sys.tables t
        INNER JOIN sys.schemas s ON t.schema_id = s.schema_id
        WHERE s.name = 'SC_TiendaOline'
        ORDER BY t.name
    """)
    
    tablas_creadas = cursor.fetchall()
    print(f"\n  Tablas encontradas en SC_TiendaOline: {len(tablas_creadas)}")
    for tabla, esquema in tablas_creadas:
        print(f"    - {esquema}.{tabla}")
    
    cursor.execute("SELECT COUNT(*) FROM SC_TiendaOline.T_Producto")
    productos_count = cursor.fetchone()[0]
    print(f"\n  Productos en la base de datos: {productos_count}")
    
    conn.close()
    
    print("\n" + "=" * 70)
    print("  ✓ BASE DE DATOS CREADA EXITOSAMENTE!")
    print("=" * 70)
    print("\nBase de datos: DB_TiendaOnline")
    print("Esquema: SC_TiendaOline")
    print(f"Tablas: {len(tablas_creadas)}")
    print(f"Productos: {productos_count}")
    print("\n✓ La base de datos está lista para usar con Django.")
    
    return True

if __name__ == '__main__':
    try:
        import pyodbc
    except ImportError:
        print("\n✗ ERROR: pyodbc no está instalado.")
        print("  Instala con: pip install pyodbc")
        sys.exit(1)
    
    success = crear_base_datos()
    sys.exit(0 if success else 1)

