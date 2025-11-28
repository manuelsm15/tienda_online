# Tienda Online de Electrodomésticos - Django

Aplicación web desarrollada con Django para la venta de electrodomésticos, utilizando SQL Server como base de datos y Tailwind CSS para el diseño.

## 🎨 Características de Diseño

- **Paleta de Colores**: Negro y azul oscuro
- **Tipografía**: Arial
- **Framework CSS**: Tailwind CSS
- **Heurísticas de Nielsen**: Implementadas en toda la aplicación

## 📋 Heurísticas de Nielsen Implementadas

1. **Visibilidad del estado del sistema**: Indicadores de carga, estados de pedidos, contador de carrito
2. **Correspondencia entre el sistema y el mundo real**: Lenguaje claro, iconos familiares
3. **Control y libertad del usuario**: Botones de navegación, opción de cancelar acciones
4. **Consistencia y estándares**: Diseño uniforme en todas las páginas
5. **Prevención de errores**: Validación de formularios, límites de stock
6. **Reconocimiento en lugar de recuerdo**: Búsqueda visible, filtros accesibles
7. **Flexibilidad y eficiencia de uso**: Atajos, enlaces rápidos
8. **Diseño estético y minimalista**: Interfaz limpia y moderna
9. **Ayudar a los usuarios a reconocer, diagnosticar y recuperarse de errores**: Mensajes de error claros
10. **Ayuda y documentación**: Información contextual en formularios

## 🚀 Instalación

### Requisitos Previos

- Python 3.9 o superior
- SQL Server (2017 o superior)
- ODBC Driver 17 for SQL Server

### Pasos de Instalación

1. **Instalar dependencias de Django**:
```bash
pip install -r requirements_django.txt
```

2. **Configurar SQL Server**:
   - Ejecutar el script `scripts/crear_bd_tienda_online.sql` en SQL Server Management Studio
   - O usar sqlcmd:
```bash
sqlcmd -S localhost -U sa -P tu_password -i scripts/crear_bd_tienda_online.sql
```

3. **Configurar variables de entorno** (opcional):
   - Crear un archivo `.env` en la raíz del proyecto:
```
DB_USER=sa
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=1433
```

4. **Realizar migraciones**:
```bash
python tienda_online/manage.py makemigrations
python tienda_online/manage.py migrate
```

5. **Crear superusuario**:
```bash
python tienda_online/manage.py createsuperuser
```

6. **Ejecutar el servidor**:
```bash
python tienda_online/manage.py runserver
```

## 📁 Estructura del Proyecto

```
tienda_online/
├── tienda_online/          # Configuración del proyecto Django
│   ├── settings.py         # Configuración (incluye conexión a SQL Server)
│   ├── urls.py             # URLs principales
│   └── ...
├── electrodomesticos/      # Aplicación principal
│   ├── models.py           # Modelos de datos
│   ├── views.py            # Vistas
│   ├── forms.py            # Formularios
│   ├── urls.py             # URLs de la aplicación
│   └── ...
├── templates/              # Templates HTML
│   ├── base.html          # Template base
│   └── electrodomesticos/ # Templates de la aplicación
├── static/                # Archivos estáticos (CSS, JS, imágenes)
├── media/                 # Archivos de medios (imágenes de productos)
└── scripts/               # Scripts SQL
    └── crear_bd_tienda_online.sql
```

## 🗄️ Base de Datos

La aplicación utiliza SQL Server con el siguiente esquema:

- **SC_TiendaOline.T_Usuario**: Usuarios del sistema
- **SC_TiendaOline.T_Direccion**: Direcciones de envío
- **SC_TiendaOline.T_Producto**: Catálogo de productos
- **SC_TiendaOline.T_Carrito**: Carrito de compras
- **SC_TiendaOline.T_Pedido**: Pedidos realizados

## 🎯 Funcionalidades

- ✅ Catálogo de productos con búsqueda y filtros
- ✅ Detalle de productos
- ✅ Carrito de compras
- ✅ Sistema de autenticación (registro y login)
- ✅ Gestión de direcciones de envío
- ✅ Proceso de checkout
- ✅ Historial de pedidos
- ✅ Panel de administración Django

## 🎨 Personalización de Colores

Los colores principales están definidos en `templates/base.html`:

- **Azul oscuro**: `#1e3a8a` (Primary)
- **Negro**: `#000000` (Secondary)
- **Azul**: `#3b82f6` (Accent)
- **Fondo oscuro**: `#0f172a`

## 📝 Notas Importantes

1. **Conexión a SQL Server**: Asegúrate de tener el ODBC Driver 17 for SQL Server instalado
2. **Migraciones**: Los modelos están configurados para usar las tablas existentes en SQL Server
3. **Media Files**: Las imágenes de productos se guardan en la carpeta `media/productos/`
4. **Autenticación**: Django usa su propio sistema de autenticación, pero los modelos están adaptados al esquema SQL

## 🔧 Configuración de SQL Server

Si tienes problemas de conexión, verifica:

1. Que SQL Server esté ejecutándose
2. Que la autenticación SQL esté habilitada
3. Que el puerto 1433 esté abierto
4. Que el usuario tenga permisos para crear tablas

## 📚 Documentación Adicional

- [Documentación de Django](https://docs.djangoproject.com/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [Heurísticas de Usabilidad de Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/)

## 👤 Autor

Desarrollado como parte del proyecto de Tienda Online de Electrodomésticos.

