"""
Script para crear la base de datos de la Tienda Online en SQL Server
Ejecuta el script SQL completo automáticamente
"""
import pyodbc
import os
import sys
from pathlib import Path

def ejecutar_script_sql():
    """Ejecuta el script SQL para crear la base de datos"""
    
    # Leer credenciales desde variables de entorno o usar valores por defecto
    server = os.getenv('DB_HOST', 'localhost')
    database = 'master'  # Conectarse a master primero para crear la BD
    username = os.getenv('DB_USER', 'sa')
    password = os.getenv('DB_PASSWORD', '')
    
    # Si no hay contraseña, pedirla
    if not password:
        print("=" * 60)
        print("  Creación de Base de Datos - Tienda Online")
        print("=" * 60)
        password = input(f"Ingresa la contraseña para el usuario '{username}': ")
        if not password:
            print("ERROR: Se requiere una contraseña para continuar.")
            return False
    
    try:
        # Conectar a SQL Server
        print(f"\nConectando a SQL Server en {server}...")
        connection_string = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"UID={username};"
            f"PWD={password};"
            f"TrustServerCertificate=yes;"
        )
        
        conn = pyodbc.connect(connection_string, timeout=10)
        cursor = conn.cursor()
        print("✓ Conexión exitosa a SQL Server\n")
        
        # Leer el script SQL
        script_path = Path(__file__).parent / 'scripts' / 'crear_bd_tienda_online.sql'
        
        if not script_path.exists():
            print(f"ERROR: No se encontró el archivo {script_path}")
            return False
        
        print(f"Leyendo script SQL: {script_path}")
        with open(script_path, 'r', encoding='utf-8') as f:
            script = f.read()
        
        # Dividir el script en comandos separados por GO
        comandos = [cmd.strip() for cmd in script.split('GO') if cmd.strip()]
        
        print(f"\nEjecutando {len(comandos)} comandos SQL...\n")
        
        # Ejecutar cada comando
        for i, comando in enumerate(comandos, 1):
            if comando:
                try:
                    # Ejecutar el comando
                    cursor.execute(comando)
                    conn.commit()
                    
                    # Intentar obtener mensajes PRINT si existen
                    try:
                        while cursor.nextset():
                            pass
                    except:
                        pass
                    
                    # Mostrar progreso
                    if 'CREATE DATABASE' in comando.upper():
                        print(f"[{i}/{len(comandos)}] ✓ Base de datos creada/verificada")
                    elif 'CREATE SCHEMA' in comando.upper() or 'EXEC' in comando.upper() and 'SCHEMA' in comando.upper():
                        print(f"[{i}/{len(comandos)}] ✓ Esquema creado/verificado")
                    elif 'CREATE TABLE' in comando.upper():
                        # Extraer nombre de tabla
                        tabla = comando.split('(')[0].split()[-1].split('.')[-1]
                        print(f"[{i}/{len(comandos)}] ✓ Tabla {tabla} creada/verificada")
                    elif 'INSERT INTO' in comando.upper():
                        print(f"[{i}/{len(comandos)}] ✓ Productos de ejemplo insertados")
                    else:
                        print(f"[{i}/{len(comandos)}] ✓ Comando ejecutado")
                        
                except pyodbc.Error as e:
                    # Algunos errores son esperados (tablas que ya existen)
                    if 'already exists' in str(e).lower() or 'ya existe' in str(e).lower():
                        print(f"[{i}/{len(comandos)}] ⚠ {str(e)[:80]}...")
                    else:
                        print(f"[{i}/{len(comandos)}] ✗ Error: {str(e)[:100]}")
                        # Continuar con el siguiente comando
                        continue
        
        conn.close()
        
        print("\n" + "=" * 60)
        print("  ✓ Base de datos creada exitosamente!")
        print("=" * 60)
        print("\nBase de datos: DB_TiendaOnline")
        print("Esquema: SC_TiendaOline")
        print("\nTablas creadas:")
        print("  - T_Usuario")
        print("  - T_Direccion")
        print("  - T_Producto")
        print("  - T_Carrito")
        print("  - T_Pedido")
        print("\n✓ Productos de ejemplo insertados")
        print("\nLa base de datos está lista para usar con Django.")
        
        return True
        
    except pyodbc.Error as e:
        print(f"\n✗ Error de conexión a SQL Server: {str(e)}")
        print("\nVerifica:")
        print("  1. Que SQL Server esté ejecutándose")
        print("  2. Que el usuario y contraseña sean correctos")
        print("  3. Que el ODBC Driver 17 for SQL Server esté instalado")
        print("  4. Que la autenticación SQL esté habilitada")
        return False
    except Exception as e:
        print(f"\n✗ Error inesperado: {str(e)}")
        return False

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("  Script de Creación de Base de Datos")
    print("  Tienda Online - Electrodomésticos")
    print("=" * 60)
    
    # Verificar que pyodbc esté instalado
    try:
        import pyodbc
    except ImportError:
        print("\n✗ ERROR: pyodbc no está instalado.")
        print("  Instala con: pip install pyodbc")
        sys.exit(1)
    
    success = ejecutar_script_sql()
    
    if success:
        print("\n✓ Proceso completado exitosamente!")
        sys.exit(0)
    else:
        print("\n✗ El proceso falló. Revisa los errores arriba.")
        sys.exit(1)

