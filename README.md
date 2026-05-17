# README – Proyecto Final Chinook Digital Music Store

## Descripción del proyecto
Este proyecto es un dashboard hecho con Python y Streamlit usando la base de datos Chinook.
El objetivo es mostrar información sobre artistas, canciones y géneros musicales de una manera fácil y visual.

El programa permite:
* Ver los artistas con más canciones.
* Buscar canciones por nombre.
* Ver los géneros musicales más populares.
* Analizar la duración promedio de canciones por género.
* Mostrar tablas y gráficos interactivos.


## Pasos para ejecutar el proyecto
### 1. Instalar las librerías necesarias
Abrir la terminal y escribir: pip install streamlit pandas matplotlib

### 2. Tener la base de datos
Guardar el archivo `chinook.db` en la misma carpeta del proyecto.

### 3. Ejecutar la aplicación
En la terminal escribir: streamlit run app.py

### 4. Abrir el dashboard
El navegador abrirá automáticamente la aplicación.


## Fuente del dataset
El proyecto usa la base de datos Chinook en SQLite.
El archivo chinook.db contiene toda la información utilizada en el dashboard y el archivo Chinook_Sqlite.sql contiene las consultas y estructura de la base de datos.

La base de datos representa una tienda digital de música e incluye información sobre:
* Artistas
* Álbumes
* Canciones
* Géneros musicales


# Explicación de las consultas del dashboard
## Consulta 1 – Top artistas
Esta consulta muestra los artistas con más canciones en la base de datos.
La información se presenta en un gráfico de barras para comparar fácilmente los artistas más populares.

## Consulta 2 – Canciones por género
Esta consulta muestra cuántas canciones hay en cada género musical.
Si el usuario selecciona artistas específicos, el dashboard solo muestra los géneros relacionados con esos artistas.

## Consulta 3 – Buscador de canciones
Esta consulta permite buscar canciones por nombre.
También muestra:
* Nombre de la canción
* Artista
* Álbum
* Género
* Duración en minutos
El usuario puede combinar la búsqueda con filtros de artistas.

## Consulta 4 – Duración promedio por género
Esta consulta calcula la duración promedio de las canciones según el género musical.
Solo se muestran géneros con canciones mayores de 3 minutos en promedio.


## Hallazgos principales
* Rock es uno de los géneros con más canciones.
* Algunos artistas tienen muchas más canciones que otros.
* Existen canciones con duración bastante larga.
* El buscador ayuda a encontrar canciones rápidamente.