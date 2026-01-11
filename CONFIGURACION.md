# ⚡ Configuración Rápida

## Paso 1: Crear archivo .env

Copia `.env.example` a `.env`:

```bash
copy .env.example .env
```

## Paso 2: Editar .env con tus datos

Abre `.env` y configura lo siguiente:

### Obligatorio:

```env
# Ya está configurado - no cambiar
SECRET_KEY=xK9mP2nQ7vL4wR8tY3sH6jF1bN5cV0zX9mP2nQ7vL4wR

# IMPORTANTE: Configurar con tu n8n
N8N_API_URL=http://localhost:5678/api/v1
N8N_API_KEY=TU_API_KEY_DE_N8N_AQUI
```

### Cómo obtener N8N_API_KEY:

1. Abre tu n8n: `http://tu-vps:5678` o `https://n8n.tudominio.com`
2. Ve a **Settings** (⚙️)
3. Ve a **API**
4. Crea una nueva API Key
5. Copia y pega en `.env`

### Opcional (para después):

```env
# Para envío de emails
SENDGRID_API_KEY=tu-key-aqui
# O
RESEND_API_KEY=tu-key-aqui

# Para pagos
STRIPE_API_KEY=tu-key-aqui
```

## Paso 3: Levantar con Docker

```bash
docker-compose up -d
```

## Paso 4: Ver logs

```bash
docker-compose logs -f app
```

Deberías ver:
```
✓ Servidor corriendo en http://0.0.0.0:8000
✓ Conexión con n8n exitosa
```

## Paso 5: Abrir en navegador

Abre: **http://localhost:8000**

---

## 🐛 Si n8n no está configurado aún

La app funcionará de todas formas, pero verás un warning:

```
⚠ n8n no está accesible. Verifica la configuración
```

Esto es normal. Puedes:
1. Configurar n8n después
2. O usar la app sin workflows automáticos por ahora

---

## 📝 Ejemplo de .env completo

```env
APP_NAME=BioTraining SaaS
APP_VERSION=1.0.0
DEBUG=True
SECRET_KEY=xK9mP2nQ7vL4wR8tY3sH6jF1bN5cV0zX9mP2nQ7vL4wR

DATABASE_URL=postgresql://biotraining:biotraining_pass@db:5432/biotraining_db
REDIS_URL=redis://redis:6379/0

# CONFIGURAR ESTO:
N8N_API_URL=http://localhost:5678/api/v1
N8N_API_KEY=n8n_api_1234567890abcdef

SENDGRID_API_KEY=
RESEND_API_KEY=
STRIPE_API_KEY=
STRIPE_WEBHOOK_SECRET=
SENTRY_DSN=

ALLOWED_ORIGINS=http://localhost:8000
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=7
HOST=0.0.0.0
PORT=8000
```

---

## ✅ Verificación

```bash
# Ver que todo esté corriendo
docker-compose ps

# Deberías ver:
# biotraining-app-1    Up
# biotraining-db-1     Up
# biotraining-redis-1  Up
```

¡Listo! 🚀
