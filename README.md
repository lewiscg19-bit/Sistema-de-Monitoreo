# Sistema de Monitoreo
Sistema de monitoreo financiero desarrollado con FastAPI, Vue.js, MongoDB y Apache Kafka para la ingestion, procesamiento, visualización y monitoreo de indicadores financieros

# Tecnologías Utilizadas 

## Backend 
- Python 3.11
- FastAPI
- MongoDB
- Kafka

## Frontend
- Vue.js
- Vite
- Axios


# Funcionalidades
- Ingesta manual de indicadores financieros
- Ingesta desde archivo excel
- Ingesta desde API externa 
- Normalizacion de datos a json
- Persistencia en MongoDB
- Visualización de registros financieros
- Registros de logs
- Publicación de eventos en Kafka

# Requisitos previos

Antes de ejecutar el sistema debe tener instalado:

- Python 3.11
- Node.js
- MongoDB
- Apache Kafka 3.6.1
- Git

# Instalacion del Backend

## Clonar repositorio
```bash
git clone https://github.com/lewiscg19-bit/Sistema-de-Monitoreo 
cd Sistema-de-Monitoreo
```

## Crear entorno virtual

``` bash
python -m venv venv
```

## Activar entorno virtual

### Windows
``` bash
venv\Scripts\activate
```
## Instalar dependencias

``` bash
pip install -r requirements.txt
```

# Configuración de MongoDB

``` bash
net start MongoDB
```

MongoDB ebe ejecutarse en:
```text
mongodb://localhost:27017
```

# Configuración de Kafka

Ir a la carpeta Kafka:
```bash
cd kafka_2.13-3.6.1
```

## Generar UUID
```bash
.\bin\windows\kafka-storage.bat random-uuid
```

## Formatear Almacenamiento

```bash
.\bin\windows\kafka-storage.bat -t UUID_GENERADO -c .\config\kraft\server.properties
```

## Iniciar Kafka

```bash
.\bin\windows\kafka-server-start.bat .\config\kraft\server.properties
```
## Iniciar consumidor Kafka
```bash
.\bin\windows\kafka-console-consumer.bat ^
 --bootstrap-server localhost:9092 ^
 --topic alertas-financieras
 ```

 # Ejecutar Backend

 Desde la raiz del proyecto:
 ```bash
 uvicorn app.main:app --reload
 ```

 Backend disponible en:
 ```text
 http://127.0.0.1:800
 ```
 Documentacion Swagger:

 ```text
 http://127.0.0.1:800/docs
 ```

 # Instalacion del Frontend

 Ir a la carpeta frontend:

 ```bash
 cd frontend
 ```

 Instalar dependencias:

 ```bash
 npm install
 ```

 Ejecutar frontend:

 ```bash
 npm run dev
 ```

 Fronten disponoble en:

 ```text
 http://localhost:5173
 ```

 # Ejecucion de pruebas unitarias
 
 ```bash
 pytest
 ```

 # Ejecuucion de prueba de rendimiento
 ## Instalar Locust
 ```bash
 pip install locust
 ```

```bash
locust
```

Interfaz disponible en:
```text
http://localhost:8089
```

# Autor
Leduar Rafael Conyedo Gracía

