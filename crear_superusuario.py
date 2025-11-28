"""
Script para crear un superusuario de Django de forma no interactiva
"""
import os
import sys
import django

# Configurar Django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_online.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Crear superusuario si no existe
username = 'admin'
email = 'admin@example.com'
password = 'admin123'

if User.objects.filter(username=username).exists():
    print(f"El usuario '{username}' ya existe.")
    user = User.objects.get(username=username)
    if user.is_superuser:
        print(f"El usuario '{username}' ya es superusuario.")
    else:
        user.is_superuser = True
        user.is_staff = True
        user.save()
        print(f"El usuario '{username}' ahora es superusuario.")
else:
    User.objects.create_superuser(username, email, password)
    print(f"Superusuario '{username}' creado exitosamente.")
    print(f"  Usuario: {username}")
    print(f"  Email: {email}")
    print(f"  Contraseña: {password}")
    print("\nIMPORTANTE: Cambia la contraseña después del primer inicio de sesión!")

