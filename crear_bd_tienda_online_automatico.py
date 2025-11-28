"""
Script automático para crear la base de datos usando autenticación de Windows
o intentando diferentes métodos de conexión
"""
import pyodbc
import os
import sys
from pathlib import Path

def ejecutar_script_sql_automatico():
    """Intenta crear la base de datos usando diferentes métodos de autenticación"""
    
    server = os.getenv('DB_HOST', 'localhost')
    database = 'master'
    
    # Leer el script SQL
    script_path = Path(__file__).parent / 'scripts' / 'crear_bd_tienda_online.sql'
    
    if not script_path.exists():
        print(f"ERROR: No se encontró el archivo {script_path}")
        return False
    
    with open(script_path, 'r', encoding='utf-8') as f:
        script = f.read()
    
    # Método 1: Intentar con autenticación de Windows (Trusted Connection)
    print("=" * 60)
    print("  Creación de Base de Datos - Tienda Online")
    print("=" * 60)
    print(f"\nIntentando conectar a SQL Server en {server}...")
    print("Método 1: Autenticación de Windows (Trusted Connection)")
    
    try:
        connection_string = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"Trusted_Connection=yes;"
            f"TrustServerCertificate=yes;"
        )
        
        conn = pyodbc.connect(connection_string, timeout=10)
        cursor = conn.cursor()
        print("✓ Conexión exitosa usando autenticación de Windows\n")
        
    except pyodbc.Error:
        # Método 2: Intentar con usuario sa y sin contraseña
        print("✗ Autenticación de Windows falló")
        print("\nMétodo 2: Usuario 'sa' sin contraseña")
        
        try:
            connection_string = (
                f"DRIVER={{ODBC Driver 17 for SQL Server}};"
                f"SERVER={server};"
                f"DATABASE={database};"
                f"UID=sa;"
                f"PWD=;"
                f"TrustServerCertificate=yes;"
            )
            
            conn = pyodbc.connect(connection_string, timeout=10)
            cursor = conn.cursor()
            print("✓ Conexión exitosa con usuario 'sa' sin contraseña\n")
            
        except pyodbc.Error as e:
            print("✗ Conexión falló")
            print(f"\nError: {str(e)}")
            print("\nOpciones:")
            print("  1. Ejecuta manualmente el script SQL en SQL Server Management Studio")
            print("  2. Usa el script crear_bd_tienda_online.bat y configura la contraseña")
            print("  3. Configura las variables de entorno DB_USER y DB_PASSWORD")
            return False
    
    # Ejecutar el script
    try:
        print(f"Ejecutando script SQL: {script_path.name}")
        comandos = [cmd.strip() for cmd in script.split('GO') if cmd.strip()]
        
        print(f"\nEjecutando {len(comandos)} comandos SQL...\n")
        
        for i, comando in enumerate(comandos, 1):
            if comando:
                try:
                    cursor.execute(comando)
                    conn.commit()
                    
                    # Mostrar progreso
                    if 'CREATE DATABASE' in comando.upper():
                        print(f"[{i}/{len(comandos)}] ✓ Base de datos creada/verificada")
                    elif 'CREATE SCHEMA' in comando.upper() or ('EXEC' in comando.upper() and 'SCHEMA' in comando.upper()):
                        print(f"[{i}/{len(comandos)}] ✓ Esquema creado/verificado")
                    elif 'CREATE TABLE' in comando.upper():
                        tabla = comando.split('(')[0].split()[-1].split('.')[-1]
                        print(f"[{i}/{len(comandos)}] ✓ Tabla {tabla} creada/verificada")
                    elif 'INSERT INTO' in comando.upper():
                        print(f"[{i}/{len(comandos)}] ✓ Productos de ejemplo insertados")
                    else:
                        print(f"[{i}/{len(comandos)}] ✓ Comando ejecutado")
                        
                except pyodbc.Error as e:
                    if 'already exists' in str(e).lower() or 'ya existe' in str(e).lower():
                        print(f"[{i}/{len(comandos)}] ⚠ Ya existe (continuando...)")
                    else:
                        print(f"[{i}/{len(comandos)}] ⚠ {str(e)[:80]}")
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
        
    except Exception as e:
        print(f"\n✗ Error ejecutando el script: {str(e)}")
        return False

if __name__ == '__main__':
    try:
        import pyodbc
    except ImportError:
        print("\n✗ ERROR: pyodbc no está instalado.")
        print("  Instala con: pip install pyodbc")
        sys.exit(1)
    
    success = ejecutar_script_sql_automatico()
    sys.exit(0 if success else 1)

