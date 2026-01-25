# 🚀 Estado de Despliegue - hunitro en EC2

## ✅ Completado

- ✅ **Instancia EC2**: 3.226.237.184
- ✅ **Docker instalado**: 29.1.5
- ✅ **Docker Compose instalado**: 5.0.2
- ✅ **Repositorio clonado**: /home/ubuntu/hunitro
- ✅ **Configuración de Security Group**: Puertos 22, 80, 8080 abiertos
- ✅ **Archivo .env.production creado** (con plantilla)
- ✅ **Dockerfile.ec2**: Optimizado para EC2
- ✅ **docker-compose.yml**: Listo para usar

---

## 📝 Próximo Paso: Editar Credenciales

### 1. Conectar a tu instancia

```bash
ssh -i ~/Downloads/hunitro-key.pem ubuntu@3.226.237.184
```

### 2. Editar variables de entorno

```bash
nano hunitro/.env.production
```

**Reemplazar TODOS estos valores** con tus claves reales:

| Variable | Valor |
|----------|-------|
| `OPENAI_API_KEY` | Tu clave de OpenAI |
| `TWILIO_ACCOUNT_SID` | Tu SID de Twilio |
| `TWILIO_AUTH_TOKEN` | Tu token de Twilio |
| `TWILIO_PHONE_NUMBER` | Tu número de Twilio |
| `SUPABASE_URL` | URL de Supabase |
| `SUPABASE_KEY` | Clave de Supabase |
| `PINECONE_API_KEY` | Clave de Pinecone |
| `AWS_ACCESS_KEY_ID` | Tu Access Key de AWS |
| `AWS_SECRET_ACCESS_KEY` | Tu Secret Key de AWS |

**Para guardar en nano:**
- Presiona `Ctrl + X`
- Presiona `Y` (yes)
- Presiona `Enter`

---

## 🎯 Iniciar la Aplicación

Una vez que hayas editado `.env.production`:

```bash
cd hunitro
docker-compose up -d
```

Espera 1-2 minutos mientras construye la imagen y descarga dependencias.

---

## ✨ Verificar que está corriendo

```bash
# Ver estado
docker-compose ps

# Ver logs
docker-compose logs -f app
```

Cuando veas:
```
 * Running on http://0.0.0.0:8080
```

¡Tu app está lista! 🎉

---

## 🌐 Acceder a tu app

Abre en tu navegador:
```
http://3.226.237.184:8080
```

---

## 📊 Comandos útiles después

```bash
# Ver logs en tiempo real
docker-compose logs -f app

# Reiniciar
docker-compose restart

# Detener
docker-compose down

# Actualizar código (después de push a GitHub)
git pull origin main
docker-compose up -d --build

# Entrar al contenedor
docker-compose exec app bash

# Ver estadísticas
docker stats
```

---

## 🔧 Archivos clave en tu instancia

```
/home/ubuntu/hunitro/
├── .env.production          ← Editar aquí (tu archivo de credenciales)
├── docker-compose.yml       ← Configuración de contenedores
├── Dockerfile.ec2           ← Imagen Docker
├── requirements.lambda.txt  ← Dependencias Python
├── app/                     ← Tu aplicación Flask
├── run.py                   ← Punto de entrada
└── ...
```

---

## ⚠️ Notas importantes

- **No pierda su `.hunitro-key.pem`** - sin ella no puede acceder
- **Nunca comita `.env.production`** a GitHub (está en `.gitignore`)
- La app **se reinicia automáticamente** si falla
- Para cambios en código: `git pull` + `docker-compose up -d --build`

---

## 🆘 Solución de problemas

### App no carga

```bash
# Ver logs detallados
docker-compose logs app | tail -100

# Verificar puerto está abierto
sudo lsof -i :8080

# Verificar .env está bien
cat hunitro/.env.production | grep -v "^#"
```

### Error de permisos con Docker

```bash
newgrp docker
```

### Necesitas conectarte de nuevo

```bash
ssh -i ~/Downloads/hunitro-key.pem ubuntu@3.226.237.184
```

---

## 📞 Resumen

| Item | Detalles |
|------|----------|
| **IP Pública** | 3.226.237.184 |
| **Puerto** | 8080 |
| **Usuario SSH** | ubuntu |
| **Clave SSH** | ~/Downloads/hunitro-key.pem |
| **Ubicación app** | /home/ubuntu/hunitro |
| **URL** | http://3.226.237.184:8080 |

---

**¡Tu infraestructura está lista! Solo falta editar las credenciales e iniciar.** 🚀
