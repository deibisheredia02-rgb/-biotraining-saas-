# 🚀 Guía de Deployment en VPS

Esta guía te ayudará a desplegar BioTraining SaaS en tu VPS junto con n8n.

## 📋 Prerrequisitos

- VPS con Ubuntu 20.04+ (mínimo 2GB RAM)
- Docker y Docker Compose instalados
- n8n ya corriendo en el VPS
- Dominio apuntando al VPS (opcional pero recomendado)

## 🔧 Paso 1: Preparar el VPS

### Instalar Docker (si no está instalado)

```bash
# Actualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Verificar instalación
docker --version
docker-compose --version
```

## 📦 Paso 2: Clonar el Proyecto

```bash
# Crear directorio para la aplicación
mkdir -p /opt/biotraining
cd /opt/biotraining

# Clonar o copiar los archivos del proyecto aquí
# (puedes usar git, scp, o rsync)
```

## 🔐 Paso 3: Configurar Variables de Entorno

```bash
# Copiar template de .env
cp .env.example .env

# Editar .env con tus credenciales
nano .env
```

### Variables Críticas a Configurar:

```env
# Cambiar a una clave secreta aleatoria
SECRET_KEY=genera-una-clave-secreta-aleatoria-aqui

# URL de tu n8n (ya corriendo en el VPS)
N8N_API_URL=http://localhost:5678/api/v1
# O si n8n está en un dominio:
# N8N_API_URL=https://n8n.tudominio.com/api/v1

# API Key de n8n (obtenerla de n8n Settings > API)
N8N_API_KEY=tu-api-key-de-n8n

# Email service (elige uno)
SENDGRID_API_KEY=tu-sendgrid-key
# O
RESEND_API_KEY=tu-resend-key

# Producción
DEBUG=False
```

### Generar SECRET_KEY:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

## 🐳 Paso 4: Configurar Docker Compose para Producción

Si n8n ya está corriendo en tu VPS, necesitamos conectar BioTraining con n8n.

### Opción A: n8n en Docker

Si n8n está en Docker, agrégalo a la misma red:

```yaml
# Agregar al docker-compose.yml
networks:
  biotraining-network:
    external: true
    name: n8n_network  # Nombre de la red de n8n
```

### Opción B: n8n en el host

Si n8n corre directamente en el VPS (no en Docker):

```yaml
# En docker-compose.yml, para el servicio app:
extra_hosts:
  - "host.docker.internal:host-gateway"

# Y en .env usar:
N8N_API_URL=http://host.docker.internal:5678/api/v1
```

## 🚀 Paso 5: Desplegar la Aplicación

```bash
# Build y levantar contenedores
docker-compose up -d --build

# Ver logs
docker-compose logs -f app

# Verificar que todo esté corriendo
docker-compose ps
```

Deberías ver:
```
NAME                COMMAND                  SERVICE   STATUS
biotraining-app-1   "python app.py"          app       Up
biotraining-db-1    "docker-entrypoint.s…"   db        Up
biotraining-redis-1 "docker-entrypoint.s…"   redis     Up
```

## 🔍 Paso 6: Verificar la Instalación

```bash
# Health check de la app
curl http://localhost:8000/health

# Verificar logs
docker-compose logs app | grep "Servidor corriendo"

# Verificar conexión con n8n
docker-compose logs app | grep "n8n"
```

## 🌐 Paso 7: Configurar Nginx (Reverse Proxy)

Para exponer la aplicación al internet con un dominio:

```bash
# Instalar Nginx
sudo apt install nginx -y

# Crear configuración
sudo nano /etc/nginx/sites-available/biotraining
```

### Configuración de Nginx:

```nginx
server {
    listen 80;
    server_name app.tudominio.com;  # Cambiar por tu dominio

    location / {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Habilitar sitio
sudo ln -s /etc/nginx/sites-available/biotraining /etc/nginx/sites-enabled/

# Test configuración
sudo nginx -t

# Reiniciar Nginx
sudo systemctl restart nginx
```

## 🔒 Paso 8: Configurar SSL con Let's Encrypt

```bash
# Instalar Certbot
sudo apt install certbot python3-certbot-nginx -y

# Obtener certificado SSL
sudo certbot --nginx -d app.tudominio.com

# Verificar renovación automática
sudo certbot renew --dry-run
```

## 📊 Paso 9: Configurar n8n para BioTraining

### En tu instancia de n8n:

1. **Generar API Key**:
   - Ir a Settings > API
   - Crear nueva API Key
   - Copiar y pegar en `.env` de BioTraining

2. **Crear credenciales de PostgreSQL**:
   - En n8n, ir a Credentials
   - Crear "Postgres" credential
   - Host: `biotraining-db-1` (nombre del contenedor)
   - Database: `biotraining_db`
   - User: `biotraining`
   - Password: `biotraining_pass`

3. **Crear credenciales de Email**:
   - Crear "SMTP" credential con tus datos de SendGrid/Resend

## 🔄 Paso 10: Inicializar Base de Datos

```bash
# Entrar al contenedor de la app
docker-compose exec app bash

# Dentro del contenedor, ejecutar:
python -c "from config import init_database; init_database()"

# Salir
exit
```

## ✅ Verificación Final

### Checklist:

- [ ] Docker containers corriendo (`docker-compose ps`)
- [ ] App accesible en `http://localhost:8000`
- [ ] n8n accesible y con API Key configurada
- [ ] Base de datos inicializada
- [ ] Nginx configurado (si aplica)
- [ ] SSL configurado (si aplica)
- [ ] Logs sin errores críticos

### Tests:

```bash
# Test 1: Health check
curl http://localhost:8000/health

# Test 2: Conexión a n8n
docker-compose logs app | grep "Conexión con n8n exitosa"

# Test 3: Base de datos
docker-compose exec db psql -U biotraining -d biotraining_db -c "\dt"
```

## 🛠️ Comandos Útiles

```bash
# Ver logs en tiempo real
docker-compose logs -f app

# Reiniciar aplicación
docker-compose restart app

# Rebuild después de cambios
docker-compose up -d --build app

# Detener todo
docker-compose down

# Detener y eliminar volúmenes (⚠️ CUIDADO: elimina datos)
docker-compose down -v

# Backup de base de datos
docker-compose exec db pg_dump -U biotraining biotraining_db > backup_$(date +%Y%m%d).sql

# Restaurar backup
docker-compose exec -T db psql -U biotraining biotraining_db < backup_20260110.sql
```

## 🔧 Troubleshooting

### Problema: App no se conecta a n8n

```bash
# Verificar que n8n esté corriendo
curl http://localhost:5678/healthz

# Verificar API Key
docker-compose exec app python -c "from services import n8n_service; print(n8n_service.health_check())"
```

### Problema: Error de base de datos

```bash
# Verificar que PostgreSQL esté corriendo
docker-compose ps db

# Ver logs de PostgreSQL
docker-compose logs db

# Conectar manualmente
docker-compose exec db psql -U biotraining -d biotraining_db
```

### Problema: Puerto 8000 ya en uso

```bash
# Cambiar puerto en docker-compose.yml
ports:
  - "8080:8000"  # Usar 8080 en lugar de 8000
```

## 📈 Monitoreo

### Ver uso de recursos:

```bash
docker stats
```

### Ver logs de errores:

```bash
docker-compose logs app | grep ERROR
```

## 🔄 Actualizar la Aplicación

```bash
# Pull últimos cambios (si usas git)
git pull

# Rebuild y restart
docker-compose up -d --build app

# Verificar
docker-compose logs -f app
```

## 🎉 ¡Listo!

Tu aplicación BioTraining SaaS debería estar corriendo en:
- **Local**: `http://localhost:8000`
- **Dominio**: `https://app.tudominio.com` (si configuraste Nginx + SSL)

Y conectada con tu instancia de n8n para automatizaciones.

---

**Soporte**: Si tienes problemas, revisa los logs con `docker-compose logs -f app`
