#!/usr/bin/env python3
import sys
import struct

# Estructura del evento de entrada de Linux
EVENT_FORMAT = 'llHHI'
EVENT_SIZE = struct.calcsize(EVENT_FORMAT)

# Mapeo de códigos de teclas (linux/input-event-codes.h)
KEY_MAP = {
    # Letras minúsculas
    16:'q', 17:'w', 18:'e', 19:'r', 20:'t', 21:'y', 22:'u', 23:'i', 24:'o', 25:'p',
    30:'a', 31:'s', 32:'d', 33:'f', 34:'g', 35:'h', 36:'j', 37:'k', 38:'l', 39:';',
    44:'z', 45:'x', 46:'c', 47:'v', 48:'b', 49:'n', 50:'m', 51:',', 52:'.', 53:'/',
    # Números
    2:'1', 3:'2', 4:'3', 5:'4', 6:'5', 7:'6', 8:'7', 9:'8', 10:'9', 11:'0',
    # Teclas especiales
    28:'\n', 57:' ', 14:'\b', 15:'\t', 1:'[ESC]', 56:'[ALT]', 29:'[CTRL]',
    42:'[SHIFT]', 54:'[SHIFT]', 58:'[CAPS]'
}

def main():
    print("="*60)
    print("🎯 LECTOR DE TECLADO LOGITECH")
    print("="*60)
    print("✅ Teclado LOGITECH: SOLO escribe AQUÍ")
    print("✅ Teclado LAPTOP: Funciona NORMAL en TODAS las apps")
    print("-"*60)
    print("📝 Escribe con el LOGITECH (verás el texto aquí)")
    print("   Presiona Ctrl+C para terminar")
    print("-"*60)
    
    buffer = ""
    try:
        while True:
            # Leer un evento del teclado
            data = sys.stdin.buffer.read(EVENT_SIZE)
            if not data:
                break
            
            # Desempaquetar los datos binarios
            tv_sec, tv_usec, tipo, codigo, valor = struct.unpack(EVENT_FORMAT, data)
            
            # Solo nos interesan eventos de tecla presionada (type=1, value=1)
            if tipo == 1 and valor == 1:
                # Obtener el carácter correspondiente
                char = KEY_MAP.get(codigo, '')
                
                if char == '\n':  # Enter
                    print(f"\n📄 Línea completa: '{buffer}'")
                    buffer = ""
                    print("\n📝 ", end='', flush=True)
                    
                elif char == '\b':  # Backspace
                    if buffer:
                        buffer = buffer[:-1]
                    print(f"\r📝 {buffer} ", end='', flush=True)
                    
                elif char and not char.startswith('['):  # Caracter normal
                    buffer += char
                    print(f"\r📝 {buffer}", end='', flush=True)
                    
    except KeyboardInterrupt:
        print("\n\n👋 Programa terminado")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
