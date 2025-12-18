# App de Clima en Tiempo Real (Python API)

Este proyecto de nivel **Junior** demuestra la capacidad de conectar una aplicación Python con servicios externos en la nube a través de **APIs REST**, manejando respuestas en formato JSON y gestionando la conectividad mediante el protocolo HTTPS.

##  Funcionalidades
- **Conectividad en Tiempo Real:** Obtiene datos climáticos precisos directamente de los servidores de OpenWeatherMap.
- **Geolocalización por Nombre:** Permite buscar el clima de cualquier ciudad del mundo pasando el nombre como argumento.
- **Procesamiento de JSON:** Deserialización de estructuras de datos complejas para extraer temperatura, humedad y descripción del estado del tiempo.
- **Manejo de Errores Robusto:** Gestiona fallos comunes como claves de API inválidas (401), ciudades no encontradas (404) y falta de conexión a internet.

##  Tecnologías utilizadas
- **Python 3.13+**
- **Librería Requests:** Para la gestión de peticiones HTTP.
- **OpenWeatherMap API:** Como proveedor de datos meteorológicos globales.
- **JSON:** Formato de intercambio de datos.

##  Requisitos previos
Para ejecutar este proyecto, necesitarás una API Key gratuita de [OpenWeatherMap](openweathermap.org).

1. Regístrate y obtén tu clave en la sección "My API Keys".
2. Instala la librería necesaria mediante pip:
   ```bash
   pip install requests
