# ⚽ FutbolZone — Backend API

Backend REST en **FastAPI + SQLAlchemy + MySQL** para el frontend FutbolZone.

---

## 📁 Estructura del proyecto

```
futbolzone-backend/
├── main.py                          ← Punto de entrada
├── requirements.txt
├── .env                             ← Variables de entorno (NO subir a git)
├── futbolzone.sql                   ← Script para crear la BD
└── app/
    ├── config/
    │   └── database.py              ← Conexión MySQL
    ├── models/
    │   ├── usuario_model.py
    │   ├── cancha_model.py
    │   ├── reserva_model.py
    │   ├── pago_model.py
    │   ├── torneo_model.py
    │   ├── horario_model.py         ← NUEVO para FutbolZone
    │   └── empleado_model.py        ← NUEVO para FutbolZone
    ├── schemas/                     ← Validación Pydantic
    ├── controllers/                 ← Lógica de negocio
    ├── routes/                      ← Endpoints
    ├── middleware/
    │   └── error_handler.py
    └── utils/
        ├── auth.py                  ← JWT + bcrypt
        └── response.py
```

---

## 🚀 Instalación y ejecución

### 1. Requisitos previos
- Python 3.11+
- MySQL 8+ (XAMPP, WAMP, o servidor local)

### 2. Crear la base de datos
Abre **phpMyAdmin** o tu cliente SQL y ejecuta:
```sql
-- Importa el archivo futbolzone.sql
```
O copia y pega el contenido de `futbolzone.sql`.

### 3. Configurar variables de entorno
Edita el archivo `.env`:
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_NAME=futbolzone

SECRET_KEY=futbolzone_adso_sena_2026_secretkey
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Correr el servidor
```bash
uvicorn main:app --reload --port 5000
```

La API queda disponible en: `http://localhost:5000`  
Documentación interactiva: `http://localhost:5000/docs`

---

## 🔑 Credenciales de prueba

| Rol | Email | Password |
|-----|-------|----------|
| Admin | admin@futbolzone.com | admin123 |
| Cliente | cliente@futbolzone.com | cliente123 |

> ⚠️ Estos hashes de bcrypt están pre-generados para las contraseñas de prueba.
> Para usuarios nuevos, el sistema hashea automáticamente con bcrypt.

---

## 📡 Endpoints disponibles

### 🔐 Usuarios — `/api/usuarios`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| POST | `/registro` | Público | Registrar nuevo usuario |
| POST | `/login` | Público | Login → retorna JWT |
| GET | `/` | Admin | Listar todos los usuarios |
| GET | `/clientes` | Admin | Listar solo clientes |
| GET | `/{id}` | Admin | Ver usuario por ID |
| PUT | `/{id}` | Admin | Actualizar usuario |
| PATCH | `/{id}/rol` | Admin | Cambiar rol |
| DELETE | `/{id}` | Admin | Desactivar usuario |

### ⚽ Canchas — `/api/canchas`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/` | Usuario | Listar canchas |
| GET | `/{id}` | Usuario | Ver cancha |
| GET | `/{id}/disponibilidad?fecha=YYYY-MM-DD` | Usuario | Ver bloques libres/ocupados |
| POST | `/` | Admin | Crear cancha |
| PUT | `/{id}` | Admin | Actualizar cancha |
| DELETE | `/{id}` | Admin | Desactivar cancha |

### 📅 Reservas — `/api/reservas`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/` | Admin | Todas las reservas |
| GET | `/mis-reservas` | Cliente | Mis reservas |
| GET | `/{id}` | Usuario | Ver reserva |
| POST | `/` | Cliente | Crear reserva (precio auto) |
| PUT | `/{id}` | Admin | Actualizar estado |
| DELETE | `/{id}` | Usuario | Cancelar reserva |

### 💳 Pagos — `/api/pagos`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/` | Admin | Todos los pagos |
| GET | `/resumen` | Admin | Totales y estadísticas |
| GET | `/mis-pagos` | Cliente | Mis pagos |
| GET | `/{id}` | Usuario | Ver pago |
| POST | `/` | Cliente | Registrar pago |
| PUT | `/{id}` | Admin | Actualizar estado |
| DELETE | `/{id}` | Admin | Marcar como reembolsado |

### 🏆 Torneos — `/api/torneos`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/` | Usuario | Listar torneos |
| GET | `/{id}` | Usuario | Ver torneo |
| GET | `/{id}/inscripciones` | Usuario | Ver inscritos |
| POST | `/` | Admin | Crear torneo |
| POST | `/inscribirme` | Cliente | Inscribirse |
| PUT | `/{id}` | Admin | Actualizar torneo |
| DELETE | `/{id}` | Admin | Cancelar torneo |
| DELETE | `/inscripciones/{id}` | Usuario | Cancelar inscripción |

### 🕒 Horarios — `/api/horarios`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/` | Usuario | Todos los horarios |
| GET | `/cancha/{cancha_id}` | Usuario | Horarios de una cancha |
| GET | `/{id}` | Usuario | Ver horario |
| POST | `/` | Admin | Crear horario |
| PUT | `/{id}` | Admin | Actualizar |
| DELETE | `/{id}` | Admin | Eliminar |

### 👨‍💼 Empleados — `/api/empleados`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/` | Admin | Listar empleados |
| GET | `/{id}` | Admin | Ver empleado |
| POST | `/` | Admin | Registrar empleado |
| PUT | `/{id}` | Admin | Actualizar |
| DELETE | `/{id}` | Admin | Desactivar |

### 📊 Reportes — `/api/reportes`
| Método | Ruta | Acceso | Descripción |
|--------|------|--------|-------------|
| GET | `/resumen` | Admin | Totales generales (dashboard) |
| GET | `/reservas-por-cancha` | Admin | Ingresos y uso por cancha |
| GET | `/ingresos-mensuales` | Admin | Ingresos agrupados por mes |

---

## 🔒 Autenticación

El login retorna un `access_token` JWT. Inclúyelo en el header de cada petición protegida:

```
Authorization: Bearer <token>
```

---

## 💡 Cómo conectar el frontend HTML

En los archivos JS del frontend, reemplaza los datos estáticos con llamadas `fetch`:

```javascript
const API = 'http://localhost:5000';
const token = localStorage.getItem('token');

// Ejemplo: obtener canchas
const res = await fetch(`${API}/api/canchas/`, {
  headers: { 'Authorization': `Bearer ${token}` }
});
const { data } = await res.json();

// Ejemplo: login
const res = await fetch(`${API}/api/usuarios/login`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ correo: email, password: password })
});
const { data } = await res.json();
localStorage.setItem('token', data.access_token);
localStorage.setItem('userRole', data.usuario.rol);
```
