# Sistema de Gestión de Restaurante 🍽️

Bienvenido al sistema de gestión para el **Menu Restaurante**. Esta aplicación está diseñada para centralizar y optimizar las operaciones diarias de un restaurante, desde la gestión de la carta hasta el seguimiento de pedidos y reservas.

## 🚀 Características Principales

Este proyecto ofrece una solución integral para:

*   **Gestión de Menú:**
    *   Administración completa de **Platos** y **Categorías**.
    *   Control de **Ingredientes** y **Alérgenos** para seguridad alimentaria.
    *   Gestión de **Reseñas** de clientes por plato.
*   **Operaciones de Salón:**
    *   Gestión de **Mesas** y asignación de **Mozos**.
    *   Sistema de **Reservas** dinámico.
*   **Pedidos y Ventas:**
    *   Creación de **Pedidos** con múltiples líneas de detalle.
    *   Seguimiento de **Pagos** (Monto, método y fecha).
*   **Logística y Proveedores:**
    *   Control de **Proveedores** y registro de **Compras** de suministros.

## 🛠️ Stack Tecnológico

*   **Lenguaje:** [Python](https://www.python.org/)
*   **Framework:** [Django 6.0.3](https://www.djangoproject.com/)
*   **Base de Datos:** [PostgreSQL](https://www.postgresql.org/) (Alojado en Supabase)
*   **Entorno:** Virtualenv para gestión de dependencias.

## 📂 Estructura del Proyecto

```text
restaurante/
├── config/             # Configuración central del proyecto (settings, urls, wsgi)
├── menu/               # Aplicación principal que contiene la lógica de negocio
│   ├── models/         # Definición de la base de datos (Entidades del restaurante)
│   ├── migrations/     # Historial de cambios en la base de datos
│   └── views.py        # Lógica de procesamiento de solicitudes
├── manage.py           # Utilidad de línea de comandos de Django
└── .gitignore          # Archivos excluidos de Git
```

## ⚙️ Instalación y Configuración

Para ejecutar este proyecto localmente, sigue estos pasos:

1.  **Clonar el repositorio:**
    ```bash
    git clone [URL_DEL_REPOSITORIO]
    cd menu_restaurante
    ```

2.  **Activar el entorno virtual:**
    ```bash
    source venv/bin/activate  # En macOS/Linux
    # o
    .\venv\Scripts\activate  # En Windows
    ```

3.  **Instalar dependencias:**
    *(Asegúrate de tener un archivo requirements.txt o instalar django manualmente)*
    ```bash
    pip install django psycopg2-binary
    ```

4.  **Configurar Variables de Entorno:**
    El proyecto está configurado para conectar con una instancia de Supabase. Asegúrate de que las credenciales en `restaurante/config/settings.py` sean correctas para tu entorno de desarrollo.

5.  **Ejecutar el servidor:**
    ```bash
    python restaurante/manage.py runserver
    ```

Accede a `http://127.0.0.1:8000/` en tu navegador. El panel de administración está disponible en `/admin/`.

---
Desarrollado como parte del sistema de gestión de menús para restaurantes.
