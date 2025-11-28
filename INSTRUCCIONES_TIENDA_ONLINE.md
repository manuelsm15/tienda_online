# Instrucciones para Configurar la Tienda Online de Electrodomésticos

## 📋 Requisitos Previos

1. **Python 3.9 o superior** instalado
2. **SQL Server** (2017 o superior) instalado y ejecutándose
3. **ODBC Driver 17 for SQL Server** instalado
4. **SQL Server Management Studio** (opcional, para ejecutar scripts SQL)

## 🚀 Pasos de Instalación

### 1. Instalar Dependencias de Python

```bash
pip install -r requirements_django.txt
```

### 2. Configurar la Base de Datos en SQL Server

#### Opción A: Usando SQL Server Management Studio (SSMS)

1. Abre SQL Server Management Studio
2. Conéctate a tu instancia de SQL Server
3. Abre el archivo `scripts/crear_bd_tienda_online.sql`
4. Ejecuta el script completo (F5)

#### Opción B: Usando sqlcmd (línea de comandos)

```bash
sqlcmd -S localhost -U sa -P tu_password -i scripts/crear_bd_tienda_online.sql
```

**Nota**: Reemplaza `tu_password` con la contraseña de tu usuario de SQL Server.

### 3. Configurar Variables de Entorno (Opcional)

Crea un archivo `.env` en la raíz del proyecto con el siguiente contenido:

```
DB_USER=sa
DB_PASSWORD=tu_password_aqui
DB_HOST=localhost
DB_PORT=1433
```

Si no creas el archivo `.env`, la aplicación usará los valores por defecto:
- Usuario: `sa`
- Host: `localhost`
- Puerto: `1433`
- Contraseña: (vacía)

### 4. Realizar Migraciones de Django

```bash
cd tienda_online
python manage.py makemigrations
python manage.py migrate
```

**Nota**: Si las tablas ya existen en SQL Server (creadas por el script SQL), Django intentará sincronizarse con ellas.

### 5. Crear Superusuario (Administrador)

```bash
python manage.py createsuperuser
```

Sigue las instrucciones para crear un usuario administrador que te permitirá acceder al panel de administración de Django.

### 6. Ejecutar el Servidor de Desarrollo

```bash
python manage.py runserver
```

La aplicación estará disponible en: **http://localhost:8000**

## 🎯 Accesos Importantes

- **Página Principal**: http://localhost:8000
- **Panel de Administración**: http://localhost:8000/admin
- **Catálogo de Productos**: http://localhost:8000/productos/

## 📝 Notas Importantes

### Sobre la Base de Datos

- El script SQL crea las tablas en el esquema `SC_TiendaOline`
- Los modelos de Django están configurados para usar estas tablas existentes
- Si necesitas recrear las tablas, puedes eliminar la base de datos y ejecutar el script nuevamente

### Sobre la Autenticación

- Django usa su propio sistema de autenticación (`auth.User`)
- Se crea un perfil extendido (`Usuario`) que se vincula con el usuario de Django
- Al registrarse, se crea automáticamente el perfil de usuario

### Sobre las Imágenes

- Las imágenes de productos se guardan en la carpeta `media/productos/`
- Asegúrate de que la carpeta `media` tenga permisos de escritura

### Solución de Problemas

#### Error de Conexión a SQL Server

1. Verifica que SQL Server esté ejecutándose
2. Verifica que la autenticación SQL esté habilitada
3. Verifica que el puerto 1433 esté abierto
4. Verifica que el usuario tenga permisos para crear/leer tablas

#### Error: "ODBC Driver 17 for SQL Server" no encontrado

1. Descarga e instala el ODBC Driver desde: https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
2. Reinicia tu terminal/IDE después de la instalación

#### Error: "No such table" o problemas con las tablas

1. Verifica que el script SQL se haya ejecutado correctamente
2. Verifica que las tablas existan en el esquema `SC_TiendaOline`
3. Ejecuta `python manage.py migrate` nuevamente

## 🎨 Personalización

### Cambiar Colores

Los colores principales están definidos en `templates/base.html` en la sección `<style>`. Puedes modificar las variables CSS:

```css
:root {
    --color-primary: #1e3a8a; /* Azul oscuro */
    --color-secondary: #000000; /* Negro */
    --color-accent: #3b82f6; /* Azul */
}
```

### Agregar Productos

Puedes agregar productos de dos formas:

1. **Desde el Panel de Administración**: http://localhost:8000/admin
2. **Directamente en SQL Server**: Insertar registros en la tabla `SC_TiendaOline.T_Producto`

## 📚 Recursos Adicionales

- [Documentación de Django](https://docs.djangoproject.com/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [Heurísticas de Usabilidad de Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/)

## ✅ Verificación de Instalación

Para verificar que todo está funcionando correctamente:

1. Accede a http://localhost:8000
2. Deberías ver la página principal con productos
3. Intenta registrarte como nuevo usuario
4. Agrega productos al carrito
5. Accede al panel de administración en http://localhost:8000/admin

Si todos estos pasos funcionan, ¡la instalación fue exitosa! 🎉

