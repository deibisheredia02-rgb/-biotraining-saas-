# 🚀 BioTraining SaaS - Inicio Rápido

## ⚡ Opción 1: Inicio Automático (Windows)

**Doble clic en `start.bat`** y listo! 🎉

El script:
1. ✅ Verifica Docker
2. ✅ Crea archivo `.env` si no existe
3. ✅ Inicia la aplicación
4. ✅ Abre el navegador automáticamente

## 💻 Opción 2: Manual

### Paso 1: Configurar .env

```bash
copy .env.example .env
```

Edita `.env` y configura tu **N8N_API_KEY** (ver `CONFIGURACION.md`)

### Paso 2: Iniciar

```bash
docker-compose up -d
```

### Paso 3: Abrir

Abre en tu navegador: **http://localhost:8000**

---

## 📋 Comandos Útiles

```bash
# Ver logs
docker-compose logs -f app

# Detener
docker-compose down

# Reiniciar
docker-compose restart app

# Ver estado
docker-compose ps
```

---

## 📚 Documentación

- **CONFIGURACION.md** - Cómo configurar .env
- **QUICKSTART.md** - Guía de 5 minutos
- **DEPLOYMENT.md** - Desplegar en VPS
- **README_FULL.md** - Documentación completa

---

## 🆘 Problemas?

### La app no inicia

```bash
# Ver logs
docker-compose logs app
```

### Puerto 8000 ocupado

Edita `docker-compose.yml` y cambia:
```yaml
ports:
  - "8080:8000"  # Usar 8080
```

### n8n no conecta

Es normal si aún no has configurado n8n. La app funcionará de todas formas.

Para configurar n8n, ver `CONFIGURACION.md`

---

## ✨ Próximos Pasos

1. ✅ Configurar n8n API key
2. ✅ Explorar la landing page
3. ✅ Crear primera campaña
4. ✅ Desplegar en VPS (ver DEPLOYMENT.md)

---

**¿Funcionó?** ¡Genial! Ahora tienes BioTraining SaaS corriendo 🚀

**¿No funcionó?** Revisa los logs: `docker-compose logs -f app`
