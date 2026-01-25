#!/bin/bash

# Script rápido de despliegue para hunitro
# Uso: source setup.sh

set -e

EC2_IP="3.226.237.184"
EC2_USER="ubuntu"
KEY_PATH="$HOME/Downloads/hunitro-key.pem"

echo "🚀 Iniciando despliegue automático..."
echo "📍 IP: $EC2_IP"
echo "🔑 Clave: $KEY_PATH"

# Verificar que la clave existe
if [ ! -f "$KEY_PATH" ]; then
    echo "❌ No se encontró la clave en $KEY_PATH"
    exit 1
fi

echo ""
echo "=========================================="
echo "PASO 1: Instalando Docker y Docker Compose"
echo "=========================================="

ssh -i "$KEY_PATH" "$EC2_USER@$EC2_IP" << 'EOFINSTALL'
    set -e
    
    echo "📥 Actualizando paquetes..."
    sudo apt-get update && sudo apt-get upgrade -y
    
    echo "🐳 Instalando Docker..."
    curl -fsSL https://get.docker.com -o get-docker.sh
    sudo sh get-docker.sh
    sudo usermod -aG docker $USER
    rm get-docker.sh
    
    echo "📦 Instalando Docker Compose..."
    sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
    sudo chmod +x /usr/local/bin/docker-compose
    
    echo "✅ Docker y Docker Compose instalados"
    docker --version
    docker-compose --version
EOFINSTALL

echo ""
echo "=========================================="
echo "PASO 2: Clonando repositorio"
echo "=========================================="

ssh -i "$KEY_PATH" "$EC2_USER@$EC2_IP" << 'EOFCLONE'
    if [ -d "hunitro" ]; then
        echo "📂 Actualizando repositorio existente..."
        cd hunitro
        git pull origin main
    else
        echo "📂 Clonando repositorio..."
        git clone https://github.com/miloferrero17/hunitro.git
        cd hunitro
    fi
    
    # Crear archivo .env.production
    if [ ! -f ".env.production" ]; then
        cp .env.example .env.production
        echo "✅ Archivo .env.production creado"
        echo ""
        echo "⚠️  IMPORTANTE: Edita .env.production con tus credenciales:"
        echo ""
        echo "Conecta nuevamente y edita:"
        echo "  nano ~/.env.production"
        echo ""
    else
        echo "✅ Archivo .env.production ya existe"
    fi
EOFCLONE

echo ""
echo "=========================================="
echo "✨ DESPLIEGUE COMPLETADO"
echo "=========================================="
echo ""
echo "PRÓXIMOS PASOS:"
echo ""
echo "1️⃣  Conecta a tu instancia:"
echo "    ssh -i $KEY_PATH $EC2_USER@$EC2_IP"
echo ""
echo "2️⃣  Edita las variables de entorno:"
echo "    nano hunitro/.env.production"
echo ""
echo "3️⃣  Inicia la aplicación:"
echo "    cd hunitro"
echo "    docker-compose up -d"
echo ""
echo "4️⃣  Verifica que esté corriendo:"
echo "    docker-compose ps"
echo "    docker-compose logs -f"
echo ""
echo "5️⃣  Accede a tu app:"
echo "    http://$EC2_IP:8080"
echo ""
