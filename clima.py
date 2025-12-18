import requests
import sys

# 1. Asegúrate de poner tu API KEY real aquí (solo los números y letras)
API_KEY = "TU_API_KEY_AQUI" 

def obtener_clima(ciudad):
    # LA URL CORRECTA PARA 2025 ES ESTA:
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    parametros = {
        'q': ciudad,
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'es'
    }
    
    try:
        respuesta = requests.get(url, params=parametros)
        
        # RACIONALIZACIÓN: Solo intentamos leer .json() si el servidor dice que todo está OK (200)
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"\n❌ Error del servidor ({respuesta.status_code}): {respuesta.text}")
            return None

    except Exception as e:
        print(f"\n❌ Error de conexión: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\n⚠️ Uso: python clima.py Posadas")
    else:
        ciudad = " ".join(sys.argv[1:])
        print(f"🔍 Buscando clima para: {ciudad}...")
        
        datos = obtener_clima(ciudad)

        if datos:
            temp = datos['main']['temp']
            desc = datos['weather'][0]['description']
            print(f"\n--- CLIMA EN {ciudad.upper()} ---")
            print(f"🌡️ Temperatura: {temp}°C")
            print(f"☁️ Estado: {desc.capitalize()}")
