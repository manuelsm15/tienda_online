# Cómo Ejecutar la Tienda Online

## ✅ Problema Solucionado

El error `ModuleNotFoundError: No module named 'tienda_online'` ha sido corregido. Ahora puedes ejecutar el servidor desde cualquier ubicación.

## 🚀 Formas de Ejecutar el Servidor

### Opción 1: Desde el directorio `tienda_online` (Recomendado)

```bash
cd tienda_online
python manage.py runserver
```

### Opción 2: Desde el directorio raíz del proyecto

```bash
# Desde: C:\Users\manue\Proyecto Hormiguero
python tienda_online\manage.py runserver
```

### Opción 3: Usando los scripts creados

**PowerShell:**
```powershell
.\ejecutar_tienda_online.ps1
```

**CMD:**
```cmd
ejecutar_tienda_online.bat
```

## 📍 Ubicaciones del Proyecto

- **Directorio raíz**: `C:\Users\manue\Proyecto Hormiguero`
- **Proyecto Django**: `C:\Users\manue\Proyecto Hormiguero\tienda_online\`
- **Aplicación**: `C:\Users\manue\Proyecto Hormiguero\electrodomesticos\`
- **Templates**: `C:\Users\manue\Proyecto Hormiguero\templates\`

## 🌐 URLs Disponibles

Una vez que el servidor esté ejecutándose:

- **Página Principal**: http://localhost:8000
- **Catálogo de Productos**: http://localhost:8000/productos/
- **Panel de Administración**: http://localhost:8000/admin
- **Registro de Usuario**: http://localhost:8000/registro/

## ⚠️ Notas Importantes

1. **Base de Datos**: Si aparece un error de conexión a SQL Server, necesitas:
   - Ejecutar el script `scripts/crear_bd_tienda_online.sql` en SQL Server
   - O configurar las credenciales en un archivo `.env`

2. **Primera Ejecución**: La primera vez que ejecutes el servidor, necesitarás:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

3. **Puerto**: Por defecto el servidor se ejecuta en el puerto 8000. Si está ocupado, puedes cambiar:
   ```bash
   python manage.py runserver 8080
   ```

## 🔧 Solución Aplicada

Se modificó el archivo `tienda_online/manage.py` para que automáticamente agregue el directorio raíz del proyecto al PYTHONPATH, permitiendo que Django encuentre el módulo `tienda_online` sin importar desde dónde ejecutes el comando.

## ✅ Verificación

Para verificar que todo está correcto:

```bash
cd tienda_online
python manage.py check
```

Si no hay errores, verás: `System check identified no issues (0 silenced).`

