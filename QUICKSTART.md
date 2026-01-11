# 🚀 Inicio Rápido - BioTraining SaaS

Guía para tener la aplicación corriendo en 5 minutos.

## ⚡ Opción 1: Con Docker (Recomendado)

```bash
# 1. Clonar/navegar al proyecto
cd biotraining-saas

# 2. Configurar variables de entorno
cp .env.example .env
# Editar .env con tus credenciales (mínimo: SECRET_KEY, N8N_API_URL, N8N_API_KEY)

# 3. Levantar todo con Docker
docker-compose up -d

# 4. Ver logs
docker-compose logs -f app

# 5. Abrir en navegador
# http://localhost:8000
```

¡Listo! La aplicación debería estar corriendo.

## 💻 Opción 2: Local (Sin Docker)

### Prerrequisitos
- Python 3.11+
- PostgreSQL 15+
- Redis 7+

### Pasos

```bash
# 1. Crear entorno virtual
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar .env
cp .env.example .env
# Editar .env con:
# - SECRET_KEY (generar con: python -c "import secrets; print(secrets.token_urlsafe(32))")
# - DATABASE_URL=postgresql://user:pass@localhost:5432/biotraining_db
# - N8N_API_URL=http://localhost:5678/api/v1
# - N8N_API_KEY=tu-api-key

# 4. Crear base de datos
# En PostgreSQL:
# CREATE DATABASE biotraining_db;

# 5. Inicializar base de datos
python -c "from config import init_database; init_database()"

# 6. Ejecutar aplicación
python app.py
```

Abrir `http://localhost:8000` en el navegador.

## 🔧 Configuración Mínima de .env

```env
# Obligatorio
SECRET_KEY=tu-secret-key-aqui
DATABASE_URL=postgresql://user:pass@localhost:5432/biotraining_db
N8N_API_URL=http://localhost:5678/api/v1
N8N_API_KEY=tu-n8n-api-key

# Opcional (para envío de emails)
SENDGRID_API_KEY=
# O
RESEND_API_KEY=

# Opcional (para pagos)
STRIPE_API_KEY=
```

## 📋 Verificación

### Checklist:
- [ ] Aplicación corre sin errores
- [ ] Landing page visible en http://localhost:8000
- [ ] Logs muestran "Servidor corriendo"
- [ ] Conexión con n8n exitosa (ver logs)

### Comandos de verificación:

```bash
# Health check
curl http://localhost:8000/health

# Ver logs (Docker)
docker-compose logs app | tail -20

# Ver logs (Local)
# Revisar terminal donde corre app.py
```

## 🐛 Problemas Comunes

### Error: "No module named 'flet'"
```bash
pip install -r requirements.txt
```

### Error: "Connection refused" (PostgreSQL)
```bash
# Verificar que PostgreSQL esté corriendo
# Windows: services.msc → buscar PostgreSQL
# Linux: sudo systemctl status postgresql
```

### Error: "n8n not accessible"
```bash
# Verificar que n8n esté corriendo
curl http://localhost:5678/healthz

# Verificar N8N_API_KEY en .env
```

## 📚 Próximos Pasos

1. **Crear usuario**: Ir a `/register`
2. **Explorar dashboard**: Ir a `/dashboard`
3. **Crear campaña**: Ir a `/campaigns/new`
4. **Configurar n8n**: Ver `DEPLOYMENT.md`

## 🆘 Ayuda

- Ver logs detallados: `docker-compose logs -f`
- Documentación completa: `README.md`
- Deployment en VPS: `DEPLOYMENT.md`
- Issues: [GitHub Issues]

---

**¿Funcionó?** ¡Genial! Ahora puedes empezar a desarrollar features adicionales.

**¿No funcionó?** Revisa los logs y la sección de troubleshooting en `DEPLOYMENT.md`.
