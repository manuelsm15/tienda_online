"""
Script para verificar la conexión a la base de datos desde Django
"""
import os
import sys
import django

# Configurar Django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_online.settings')
django.setup()

from django.db import connection

print("=" * 60)
print("  Verificación de Conexión a Base de Datos")
print("=" * 60)
print()

try:
    # Intentar conectar
    with connection.cursor() as cursor:
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        print(f"✓ Conexión exitosa!")
        print(f"  Versión SQL Server: {version.split(chr(10))[0]}")
        
        cursor.execute("SELECT @@SERVERNAME")
        server = cursor.fetchone()[0]
        print(f"  Servidor: {server}")
        
        cursor.execute("SELECT DB_NAME()")
        database = cursor.fetchone()[0]
        print(f"  Base de datos: {database}")
        
        # Verificar tablas
        cursor.execute("""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_SCHEMA = 'SC_TiendaOline'
        """)
        tablas = cursor.fetchone()[0]
        print(f"  Tablas en SC_TiendaOline: {tablas}")
        
        # Verificar productos
        cursor.execute("SELECT COUNT(*) FROM SC_TiendaOline.T_Producto")
        productos = cursor.fetchone()[0]
        print(f"  Productos: {productos}")
        
    print("\n✓ La conexión está funcionando correctamente!")
    print("  Django puede conectarse a SQL Server sin problemas.")
    
except Exception as e:
    print(f"✗ Error de conexión: {str(e)}")
    print("\nVerifica:")
    print("  1. Que SQL Server esté ejecutándose")
    print("  2. Que la configuración en settings.py sea correcta")
    print("  3. Que tengas permisos para acceder a la base de datos")
    sys.exit(1)

