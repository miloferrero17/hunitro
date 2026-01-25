# Guía de Despliegue en EC2 con Docker

## Requisitos previos

1. **Instancia EC2 activa**
   - Recomendado: Ubuntu 22.04 LTS o superior
   - Tipo: t3.micro mínimo (depende del tráfico)
   - Almacenamiento: 20GB+ disponibles

2. **Security Group configurado**
   - Puerto 8080 abierto (o el que uses)
   - Puerto 22 para SSH

3. **SSH Key**
   - Tener acceso a la clave `.pem`
   - Permisos correctos: `chmod 400 your-key.pem`

## Paso 1: Preparar la instancia EC2

### Conectarse vía SSH
```bash
ssh -i /path/to/key.pem ubuntu@your-ec2-ip
```

### Actualizar sistema
```bash
sudo apt-get update && sudo apt-get upgrade -y
```

### Instalar Docker y Docker Compose
```bash
# Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
newgrp docker

# Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Verificar instalación
docker --version
docker-compose --version
```

## Paso 2: Clonar el repositorio

```bash
git clone https://github.com/miloferrero17/hunitro.git
cd hunitro
```

## Paso 3: Configurar variables de entorno

```bash
# Copiar plantilla
cp .env.example .env.production

# Editar con tus variables
nano .env.production
```

**Variables necesarias:**
```
FLASK_ENV=production
OPENAI_API_KEY=your-key
TWILIO_ACCOUNT_SID=your-sid
TWILIO_AUTH_TOKEN=your-token
SUPABASE_URL=your-url
SUPABASE_KEY=your-key
PINECONE_API_KEY=your-key
AWS_ACCESS_KEY_ID=your-id
AWS_SECRET_ACCESS_KEY=your-secret
```

## Paso 4: Iniciar con Docker Compose

```bash
# Construir imagen
docker-compose build

# Iniciar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f

# Ver estado
docker-compose ps
```

## Paso 5: Verificar despliegue

```bash
# Health check
curl http://localhost:8080

# Ver logs en tiempo real
docker-compose logs -f app

# Entrar al contenedor
docker-compose exec app bash
```

## Comandos útiles

### Reiniciar servicios
```bash
docker-compose restart
```

### Detener servicios
```bash
docker-compose down
```

### Reconstruir y reiniciar
```bash
docker-compose up -d --build
```

### Ver logs específicos
```bash
docker-compose logs app --tail=50
```

### Eliminar todo (incluyendo volúmenes)
```bash
docker-compose down -v
```

## Automatización con Script

Desde tu máquina local:

```bash
chmod +x deploy.sh
./deploy.sh ubuntu your-ec2-ip ~/.ssh/your-key.pem
```

## Configurar Nginx como proxy inverso (Opcional)

```bash
sudo apt-get install -y nginx

# Editar configuración
sudo nano /etc/nginx/sites-available/default
```

Añadir:
```nginx
server {
    listen 80;
    server_name your-domain-or-ip;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Reiniciar Nginx:
```bash
sudo systemctl restart nginx
```

## Monitoreo y Mantenimiento

### Ver uso de recursos
```bash
docker stats
```

### Actualizar código
```bash
git pull origin main
docker-compose up -d --build
```

### Limpiar imágenes no usadas
```bash
docker image prune -a
```

### Ver historial de cambios
```bash
docker-compose logs app --tail=100
```

## Solución de problemas

### Puerto ya en uso
```bash
sudo lsof -i :8080
# O cambiar puerto en docker-compose.yml
```

### Permisos denegados con Docker
```bash
# El usuario necesita estar en grupo docker
sudo usermod -aG docker $USER
# Reiniciar sesión o ejecutar:
newgrp docker
```

### Contenedor se detiene inmediatamente
```bash
# Ver logs
docker-compose logs app

# Verificar configuración de .env
cat .env.production
```

## SSL con Let's Encrypt (Opcional)

```bash
sudo apt-get install -y certbot python3-certbot-nginx

sudo certbot --nginx -d your-domain.com

# Auto-renovación
sudo systemctl enable certbot.timer
```

## Recursos útiles

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [Flask Production Deployment](https://flask.palletsprojects.com/deployment/)
