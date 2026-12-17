# Floreria Smart API

API REST desarrollada con **FastAPI**, **SQLAlchemy** y **SQLite** para administrar los clientes de una floreria.

## Funcionalidades

- Crear clientes
- Consultar un cliente por su identificador
- Listar todos los clientes
- Validacion de nombre y valores para estado y prioridad
- Creacion automatica de las tablas al iniciar la aplicacion

## Tecnologias

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

## Requisitos

- Python 3.10 o superior
- `pip`

## Instalacion

### 1. Clonar el repositorio

```bash
git clone https://github.com/DanielaTola/floreria_smart.git
cd floreria_smart
```

### 2. Crear y activar un entorno virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

En Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

## Configuracion

Puedes crear un archivo `.env` en la raiz del proyecto. Estas son las opciones disponibles:

| Variable | Valor predeterminado | Descripcion |
|---|---|---|
| `APP_NAME` | `Floreria Smart API` | Nombre de la aplicacion |
| `APP_ENV` | `development` | Entorno de ejecucion |
| `DATABASE_URL` | `sqlite:///./floreria_smart.db` | URL de la base de datos |
| `SQLALCHEMY_ECHO` | `false` | Muestra las consultas SQL en la consola |
| `SECRET_KEY` | `change-me` | Clave para configuraciones de seguridad |
| `ALGORITHM` | `HS256` | Algoritmo de seguridad |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30` | Duracion de los tokens |

Ejemplo de `.env`:

```env
APP_NAME=Floreria Smart API
APP_ENV=development
DATABASE_URL=sqlite:///./floreria_smart.db
SQLALCHEMY_ECHO=false
SECRET_KEY=change-this-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

> No subas tu archivo `.env` al repositorio ni uses `change-me` en produccion.

## Ejecutar la aplicacion

Desde la raiz del proyecto:

```bash
uvicorn app.main:app --reload
```

La API queda disponible en:

- Aplicacion: http://127.0.0.1:8000
- Documentacion interactiva Swagger: http://127.0.0.1:8000/docs
- Documentacion ReDoc: http://127.0.0.1:8000/redoc

## Endpoints

| Metodo | Ruta | Descripcion |
|---|---|---|
| `POST` | `/clients/` | Crear un cliente |
| `GET` | `/clients/` | Obtener todos los clientes |
| `GET` | `/clients/{client_id}` | Obtener un cliente por ID |

### Crear un cliente

```bash
curl -X POST "http://127.0.0.1:8000/clients/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Daniela",
    "last_name": "Perez",
    "email": "daniela@example.com",
    "phone": "3001234567",
    "address": "Calle 12 # 34-56",
    "city": "Bogota",
    "identification_number": "1234567890",
    "status": "active",
    "priority": "high"
  }'
```

Valores permitidos:

- `status`: `active` o `inactive`
- `priority`: `low`, `medium` o `high`

### Obtener todos los clientes

```bash
curl "http://127.0.0.1:8000/clients/"
```

### Obtener un cliente por ID

```bash
curl "http://127.0.0.1:8000/clients/{client_id}"
```

## Estructura del proyecto

```text
floreria_smart/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── models/
│   │   └── client.py
│   ├── routers/
│   │   └── clients.py
│   ├── schemas/
│   │   └── client.py
│   ├── service/
│   │   └── client_service.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Base de datos

Por defecto se utiliza SQLite y se crea el archivo `floreria_smart.db` en la raiz del proyecto. Al iniciar la aplicacion, SQLAlchemy crea las tablas que no existan.

Para usar otra base de datos, configura `DATABASE_URL` en `.env`, por ejemplo:

```env
DATABASE_URL=postgresql://usuario:password@localhost:5432/floreria_smart
```

## Pruebas

Actualmente el proyecto no incluye una suite de pruebas automatizadas.

## Posibles mejoras

- Agregar endpoints para actualizar y eliminar clientes
- Incorporar pruebas unitarias y de integracion
- Validar campos obligatorios y formatos de correo electronico
- Agregar autenticacion y autorizacion
- Migrar configuraciones de seguridad y entornos
- Preparar despliegue con Docker

## Licencia

Este proyecto no incluye un archivo de licencia. Agrega uno antes de publicar o distribuir el codigo.