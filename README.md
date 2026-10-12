# Seminario de Integración

Bienvenido al repositorio oficial de la materia **Seminario de Integración**. Este espacio está destinado al desarrollo de proyectos integradores combinando tecnologías modernas de desarrollo backend y frontend, así como las mejores prácticas para la gestión de entornos e infraestructura de software.

---

## 📚 Tecnologías y Mini Conceptos

### 🐍 1. Python
**¿Qué es?**  
Python es un lenguaje de programación de alto nivel, interpretado y de propósito general, reconocido por su sintaxis clara y legible.

* **Puntos Clave:**
  * **Tipado Dinámico y Fuerte:** Permite escribir código rápido sin declarar tipos explícitamente, pero prevé conversiones implícitas no válidas.
  * **Versatilidad:** Se utiliza en desarrollo web, inteligencia artificial, ciencia de datos, automatización y más.
  * **Ecosistema:** Cuenta con una vasta biblioteca estándar y un paquete gigante de librerías de terceros (PyPI).

---

### ⚡ 2. uv
**¿Qué es?**  
`uv` es un gestor de paquetes y entornos virtuales de Python extremadamente rápido, escrito en Rust, diseñado para reemplazar herramientas tradicionales como `pip`, `pip-tools` y `virtualenv`.

* **Puntos Clave:**
  * **Rendimiento:** Hasta 10-100 veces más rápido que `pip`.
  * **Gestión Integrada:** Permite instalar versiones de Python, gestionar dependencias y crear entornos virtuales (`.venv`) en un solo flujo.
  * **Compatibilidad:** Mantiene compatibilidad directa con los estándares de `pip` y archivos `requirements.txt` o `pyproject.toml`.

---

### 🚀 3. FastAPI
**¿Qué es?**  
FastAPI es un framework web moderno, rápido (de alto rendimiento) para construir APIs con Python basadas en estándares como OpenAPI y JSON Schema.

* **Puntos Clave:**
  * **Basado en Tipos (Pydantic):** Utiliza los *type hints* de Python para validación automática de datos y serialización.
  * **Alto Rendimiento:** Construido sobre **Starlette** y **Uvicorn**, alcanzando velocidades comparables con NodeJS y Go.
  * **Documentación Automática:** Genera interfaces interactivas de documentación (Swagger UI y ReDoc) de manera nativa sin configuración adicional.

---

### 🅰️ 4. Angular
**¿Qué es?**  
Angular es un framework de desarrollo frontend de código abierto mantenido por Google, utilizado para construir aplicaciones web de una sola página (*Single Page Applications* - SPA).

* **Puntos Clave:**
  * **TypeScript Nativo:** Escrito e impulsado por TypeScript, proporcionando autocompletado, autodetectación de errores y tipado estático.
  * **Arquitectura Basada en Componentes:** Facilita la reutilización de código mediante módulos, componentes, servicios y directivas.
  * **Inyección de Dependencias y Enrutamiento:** Incluye soluciones integradas para la gestión de estado, comunicación HTTP, formulación avanzada y rutas.

---

## 🛠️ Requisitos Previos

Antes de comenzar a trabajar en el proyecto, asegúrate de tener instalado:

* **Python 3.10+**
* **uv** (Gestor de entorno Python):
  ```bash
  # Instalación en macOS/Linux
  curl -LsSf https://astral.sh/uv/install.sh | sh

  # Instalación en Windows (PowerShell)
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
* **Node.js (LTS)** y **npm**
* **Angular CLI**:
  ```bash
  npm install -g @angular/cli
  ```

---

## 📁 Estructura del Repositorio

```text
.
├── backend/            # API REST desarrollada con FastAPI y gestionada con uv
│   ├── app/            # Código fuente de la aplicación (Rutas, Modelos, Esquemas)
│   ├── pyproject.toml  # Configuración y dependencias de Python (uv)
│   └── .venv/          # Entorno virtual de Python
│
├── frontend/           # Aplicación cliente desarrollada en Angular
│   ├── src/            # Componentes, servicios y vistas
│   └── package.json    # Dependencias de Node.js / Angular
│
├── .gitignore          # Archivo global para omitir rastreo de archivos no deseados
└── README.md           # Documentación general de la materia
```

---

## ⚙️ Guía de Inicio Rápido

### 1. Configuración del Backend (FastAPI + uv)

```bash
# Entrar al directorio del backend
cd backend

# Crear el entorno virtual e instalar dependencias con uv
uv sync

# Activar el entorno virtual
# En Linux/macOS:
source .venv/bin/activate
# En Windows (PowerShell):
.venv\Scripts\activate

# Ejecutar el servidor de desarrollo
uvicorn app.main:app --reload
```
La documentación de la API estará disponible en: `http://127.0.0.1:8000/docs`

### 2. Configuración del Frontend (Angular)

```bash
# Entrar al directorio del frontend
cd frontend

# Iniciar el servidor de desarrollo
ng serve --open
```
La aplicación Angular estará disponible en: `http://localhost:4200/`

---

## 📝 Evaluaciones y Entregas

* **Módulo 1:** Repaso avanzado de Python y estructuración con `uv`.
* **Módulo 2:** Construcción de APIs Asíncronas y Modelado de Datos con FastAPI.
* **Módulo 3:** Creación de cliente SPA y Consumo de APIs con Angular.
* **Proyecto Final:** Integración Fullstack, Autenticación y Despliegue.