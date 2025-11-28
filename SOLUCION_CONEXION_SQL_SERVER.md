# Solución al Error de Conexión SQL Server en Django

## Problema Resuelto

El error `OperationalError: TCP Provider: No se puede establecer una conexión` se debía a que la configuración de Django no estaba usando correctamente la autenticación de Windows (Trusted Connection).

## Solución Aplicada

Se modificó `tienda_online/settings.py` para:

1. **Detectar automáticamente el método de autenticación**:
   - Si no hay `DB_USER` o `DB_PASSWORD` configurados → Usa autenticación de Windows
   - Si están configurados → Usa autenticación SQL Server

2. **Configuración para Trusted Connection**:
   - No incluir `USER` ni `PASSWORD` en la configuración
   - Agregar `Trusted_Connection=yes` en `extra_params`

## Configuración Actual

```python
# Autenticación de Windows (Trusted Connection) - Por defecto
DATABASES = {
    'default': {
        'ENGINE': 'sql_server.pyodbc',
        'NAME': 'DB_TiendaOnline',
        'HOST': 'localhost',
        'PORT': '1433',
        'OPTIONS': {
            'driver': 'ODBC Driver 17 for SQL Server',
            'extra_params': 'Trusted_Connection=yes;TrustServerCertificate=yes',
        },
    }
}
```

## Si Necesitas Usar Autenticación SQL Server

Configura las variables de entorno:

```bash
set DB_USER=sa
set DB_PASSWORD=tu_contraseña
set DB_HOST=localhost
set DB_PORT=1433
```

O crea un archivo `.env`:

```
DB_USER=sa
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=1433
```

## Verificación

Para verificar que la conexión funciona:

```bash
cd tienda_online
python manage.py check
```

Deberías ver: `System check identified no issues (0 silenced).`

## Ejecutar el Servidor

```bash
cd tienda_online
python manage.py runserver
```

Luego accede a:
- http://localhost:8000 - Página principal
- http://localhost:8000/admin - Panel de administración

## Estado Actual

✅ Base de datos creada: `DB_TiendaOnline`
✅ Esquema creado: `SC_TiendaOline`
✅ Tablas creadas: 5 tablas
✅ Productos de ejemplo: 8 productos
✅ Conexión Django funcionando
✅ Servidor listo para ejecutar

