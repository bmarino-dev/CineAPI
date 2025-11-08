# 🎬 CineApp — API de Películas y Reseñas (Django REST Framework)

**CineApp** es una API desarrollada con **Django REST Framework (DRF)** que permite gestionar películas, usuarios y reseñas.  
Incluye autenticación con JWT, cálculo automático del rating promedio, filtros, búsqueda, ordenamiento y paginación.  

---

## 🚀 Características principales

- 🔐 **Autenticación con JWT** (login, refresh, protección de endpoints)
- 🎥 **CRUD completo de Películas** (crear, listar, editar, eliminar)
- ✍️ **CRUD de Reseñas** asociadas a películas y usuarios
- ⭐ **Cálculo automático del promedio de calificación**
- 🔎 **Filtros, búsqueda y ordenamiento** integrados con `django-filter` y `rest_framework.filters`
- 📄 **Paginación configurada en `settings.py`**
- ⚙️ **Serializers, ViewSets y Routers** para una API limpia y escalable
- 🧪 **Testeo desde shell, Postman o panel admin**
- 🧰 **Configuración segura con variables de entorno (`.env` + python-decouple)**

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Descripción |
|-------------|--------------|
| **Python 3.x** | Lenguaje principal |
| **Django** | Framework backend |
| **Django REST Framework (DRF)** | API REST |
| **django-filter** | Filtros avanzados |
| **SimpleJWT** | Autenticación por tokens JWT |
| **SQLite3** | Base de datos por defecto |
| **python-decouple** | Manejo seguro de variables de entorno |

---

## 📦 Instalación y configuración

### 1️⃣ Clonar el repositorio
    
1.  Clona este repositorio en tu máquina local.
2.  Navega al directorio del proyecto en tu terminal.
3.  Crea un entorno virtual y actívalo (recomendado):

     ```bash
    python -m venv venv
    # En Windows:
    venv\Scripts\activate
    # En macOS/Linux:
    source venv/bin/activate
    ```
4.  Instala las dependencias del proyecto:
    ```
    pip install -r requirements.txt
    ```
5.  Aplica las migraciones de la base de datos para crear las tablas necesarias:
    ```bash
    python manage.py migrate
    ```
6.  (Opcional) Crea un superusuario para acceder al panel de administración de Django:
    ```bash
    python manage.py createsuperuser
    ```
7.  Inicia el servidor de desarrollo:
    ```bash
    python manage.py runserver
    ```
    Abre tu navegador web y visita `http://127.0.0.1:8000` para ver la aplicación.