#!/bin/bash
# Script para capturar SOLO el teclado Logitech

# Ruta del comando intercept (según tu which intercept)
INTERCEPT="/usr/local/bin/intercept"
EVENTO="/dev/input/event6"  # Logitech USB Keyboard

# Colores
VERDE='\033[0;32m'
AMARILLO='\033[1;33m'
CYAN='\033[0;36m'
ROJO='\033[0;31m'
NC='\033[0m'

clear
echo -e "${VERDE}════════════════════════════════════════════════════${NC}"
echo -e "${VERDE}   🎯 CAPTURADOR DE TECLADO LOGITECH${NC}"
echo -e "${VERDE}════════════════════════════════════════════════════${NC}"
echo -e "${AMARILLO}📌 Directorio: $(pwd)${NC}"
echo -e "${AMARILLO}📌 Usando evento: $EVENTO${NC}"
echo -e "${CYAN}⌨️  LOGITECH → Solo escribe en esta terminal${NC}"
echo -e "${CYAN}⌨️  LAPTOP   → Funciona en TODAS las aplicaciones${NC}"
echo -e "${VERDE}────────────────────────────────────────────────────${NC}"

# Verificar que el comando intercept existe
if [ ! -f "$INTERCEPT" ]; then
    echo -e "${ROJO}❌ Error: No se encuentra intercept en $INTERCEPT${NC}"
    echo "   Buscando intercept en el sistema..."
    which intercept
    exit 1
fi

# Verificar que el evento existe
if [ ! -e "$EVENTO" ]; then
    echo -e "${ROJO}❌ Error: No existe $EVENTO${NC}"
    echo "   Verifica que el teclado Logitech está conectado"
    echo -e "${AMARILLO}   Eventos disponibles:${NC}"
    ls -la /dev/input/event*
    exit 1
fi

# Verificar que el archivo Python existe
if [ ! -f "lector_logitech.py" ]; then
    echo -e "${ROJO}❌ Error: No existe lector_logitech.py en $(pwd)${NC}"
    ls -la
    exit 1
fi

echo -e "${VERDE}✅ Todo listo. Ejecutando...${NC}"
echo -e "${VERDE}────────────────────────────────────────────────────${NC}"
echo -e "${AMARILLO}📝 Escribe con el LOGITECH (verás el texto aquí)${NC}"
echo -e "${AMARILLO}   Presiona Ctrl+C para terminar${NC}"
echo -e "${VERDE}────────────────────────────────────────────────────${NC}"
echo ""

# Ejecutar
sudo $INTERCEPT -g $EVENTO | python3 lector_logitech.py
