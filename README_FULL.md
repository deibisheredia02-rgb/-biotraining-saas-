# 🚀 BioTraining SaaS

**Plataforma de Automatización de Marketing Digital** construida con Python + Flet + n8n

---

## ⚡ Inicio Rápido (2 minutos)

### Windows:
```bash
# Doble clic en:
start.bat
```

### Linux/Mac:
```bash
docker-compose up -d
```

Luego abre: **http://localhost:8000**

---

## 📖 Documentación

| Documento | Descripción |
|-----------|-------------|
| **[INICIO.md](./INICIO.md)** | 👈 Empieza aquí - Instrucciones simples |
| **[CONFIGURACION.md](./CONFIGURACION.md)** | Configurar .env y n8n |
| **[QUICKSTART.md](./QUICKSTART.md)** | Guía de 5 minutos |
| **[DEPLOYMENT.md](./DEPLOYMENT.md)** | Desplegar en VPS |
| **[README_FULL.md](./README_FULL.md)** | Documentación técnica completa |

---

## ✨ Características

- ✅ **Landing Page** moderna con glassmorphism
- ✅ **Integración con n8n** para workflows automáticos
- ✅ **Base de datos** PostgreSQL
- ✅ **Autenticación** JWT + Bcrypt
- ✅ **Email** SendGrid/Resend
- ✅ **Docker** deployment listo
- ✅ **VPS ready** con guía completa

---

## 🛠️ Stack Tecnológico

- **Frontend**: Flet (Python UI framework)
- **Backend**: Python 3.11+
- **Database**: PostgreSQL 15
- **Cache**: Redis 7
- **Automation**: n8n (integración via API)
- **Deployment**: Docker + Docker Compose

---

## 📁 Estructura

```
biotraining-saas/
├── app.py              # Aplicación principal
├── config/             # Configuración
├── models/             # Base de datos (User, Campaign, Workflow)
├── services/           # n8n, Email
├── views/              # UI (Landing, Dashboard, etc)
├── start.bat           # Inicio automático Windows
└── docker-compose.yml  # Orquestación
```

---

## 🎯 Próximos Pasos

1. **Configurar**: Edita `.env` con tu n8n API key
2. **Iniciar**: Ejecuta `start.bat` o `docker-compose up -d`
3. **Explorar**: Abre http://localhost:8000
4. **Desarrollar**: Agrega nuevas vistas en `views/`
5. **Desplegar**: Sigue `DEPLOYMENT.md` para VPS

---

## 🆘 Ayuda

```bash
# Ver logs
docker-compose logs -f app

# Detener
docker-compose down

# Reiniciar
docker-compose restart app
```

**Problemas?** Ver [INICIO.md](./INICIO.md) o [DEPLOYMENT.md](./DEPLOYMENT.md)

---

## 📊 Estado del Proyecto

- ✅ **MVP Funcional** - Landing page lista
- ✅ **n8n Integration** - Servicio completo
- ✅ **Docker Ready** - Deployment configurado
- 🚧 **Dashboard** - Por implementar
- 🚧 **Auth Views** - Por implementar
- 🚧 **Campaign Manager** - Por implementar

---

## 📄 Licencia

© 2026 BioTraining Consultores

---

**Versión**: 1.0.0  
**Última actualización**: Enero 2026

🎉 **¡Listo para usar!** Ejecuta `start.bat` y comienza a desarrollar.
