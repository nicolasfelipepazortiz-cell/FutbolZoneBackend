from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config.database import engine, Base
import app.models  # Registra todos los modelos

from app.routes.usuario_routes  import router as usuario_router
from app.routes.cancha_routes   import router as cancha_router
from app.routes.reserva_routes  import router as reserva_router
from app.routes.torneo_routes   import router as torneo_router
from app.routes.pago_routes     import router as pago_router
from app.routes.horario_routes  import router as horario_router
from app.routes.empleado_routes import router as empleado_router
from app.routes.reporte_routes  import router as reporte_router

from app.middleware.error_handler import (
    http_exception_handler,
    validation_exception_handler,
    internal_exception_handler
)

# ================================================
# CREAR TABLAS AUTOMÁTICAMENTE
# ================================================
Base.metadata.create_all(bind=engine)

# ================================================
# APP
# ================================================
app = FastAPI(
    title="⚽ FutbolZone API",
    description="Backend para gestión de canchas sintéticas — FutbolZone",
    version="1.0.0"
)

# ================================================
# CORS — permite que el frontend HTML pueda consumir la API
# ================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ================================================
# MANEJO DE ERRORES GLOBAL
# ================================================
app.add_exception_handler(StarletteHTTPException,  http_exception_handler)
app.add_exception_handler(RequestValidationError,  validation_exception_handler)
app.add_exception_handler(Exception,               internal_exception_handler)

# ================================================
# ROUTERS
# ================================================
app.include_router(usuario_router)
app.include_router(cancha_router)
app.include_router(reserva_router)
app.include_router(torneo_router)
app.include_router(pago_router)
app.include_router(horario_router)
app.include_router(empleado_router)
app.include_router(reporte_router)


@app.get("/", tags=["Root"])
def root():
    return {
        "success": True,
        "message": "FutbolZone API funcionando ⚽",
        "version": "1.0.0",
        "docs": "/docs"
    }


# ================================================
# CORRER: uvicorn main:app --reload --port 5000
# ================================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="localhost", port=5000, reload=True)
