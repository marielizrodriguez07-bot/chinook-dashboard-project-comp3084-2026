# Proyecto Final — Chinook Digital Music Store
import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Chinook Dashboard", layout="wide")

# CONEXION
@st.cache_resource
def get_connection():
    return sqlite3.connect("chinook.db", check_same_thread=False)

# CARGAR DATOS
@st.cache_data
def load_artists(_con):
    return pd.read_sql("SELECT Name FROM Artist ORDER BY Name", _con)
con = get_connection()
artists = load_artists(con)

# TITULO
st.title("Chinook Digital Music Store")

# SIDEBAR
st.sidebar.header("Filtros")
selected_artists = st.sidebar.multiselect("Selecciona artistas", artists["Name"].tolist())
top_n = st.sidebar.slider("Top artistas", min_value=5, max_value=20, value=10)
search = st.sidebar.text_input("Buscar canción")
if len(selected_artists) == 0 and search == "":
    st.sidebar.info("Mostrando información general de la base de datos.")

# QUERY 1
# TOP ARTISTAS
df_top = pd.read_sql(
    f"SELECT Artist.Name AS artista, COUNT(Track.TrackId) AS total_canciones "
    f"FROM Track "
    f"JOIN Album ON Track.AlbumId = Album.AlbumId "
    f"JOIN Artist ON Album.ArtistId = Artist.ArtistId "
    f"GROUP BY Artist.Name "
    f"ORDER BY total_canciones DESC "
    f"LIMIT ?",
    con,
    params=[top_n]
)

# QUERY 2
# GENEROS
if len(selected_artists) == 0:
    df_genre = pd.read_sql(
        f"SELECT Genre.Name AS genero, "
        f"COUNT(Track.TrackId) AS total "
        f"FROM Track "
        f"JOIN Genre ON Track.GenreId = Genre.GenreId "
        f"GROUP BY Genre.Name "
        f"ORDER BY total DESC",
        con
    )
else:
    placeholders = ",".join(["?"] * len(selected_artists))
    df_genre = pd.read_sql(
        f"SELECT Genre.Name AS genero, COUNT(Track.TrackId) AS total "
        f"FROM Track "
        f"JOIN Album ON Track.AlbumId = Album.AlbumId "
        f"JOIN Artist ON Album.ArtistId = Artist.ArtistId "
        f"JOIN Genre ON Track.GenreId = Genre.GenreId "
        f"WHERE Artist.Name IN ({placeholders}) "
        f"GROUP BY Genre.Name "
        f"ORDER BY total DESC",
        con,
        params=selected_artists
    )

# QUERY 3
# BUSCADOR
if len(selected_artists) == 0:
    df_search = pd.read_sql(
        f"SELECT Track.Name AS cancion, Artist.Name AS artista, Album.Title AS album, Genre.Name AS genero, ROUND(Track.Milliseconds / 60000.0, 2) AS minutos "
        f"FROM Track "
        f"JOIN Album ON Track.AlbumId = Album.AlbumId "
        f"JOIN Artist ON Album.ArtistId = Artist.ArtistId "
        f"JOIN Genre ON Track.GenreId = Genre.GenreId "
        f"WHERE Track.Name LIKE ? "
        f"ORDER BY minutos DESC",
        con,
        params=[f"%{search}%"]
    )
else:
    placeholders = ",".join(["?"] * len(selected_artists))
    df_search = pd.read_sql(
        f"SELECT Track.Name AS cancion, Artist.Name AS artista, Album.Title AS album, Genre.Name AS genero, ROUND(Track.Milliseconds / 60000.0, 2) AS minutos "
        f"FROM Track "
        f"JOIN Album ON Track.AlbumId = Album.AlbumId "
        f"JOIN Artist ON Album.ArtistId = Artist.ArtistId "
        f"JOIN Genre ON Track.GenreId = Genre.GenreId "
        f"WHERE Track.Name LIKE ? AND Artist.Name IN ({placeholders}) "
        f"ORDER BY minutos DESC",
        con,
        params=[f"%{search}%"] + selected_artists
    )
# QUERY 4
# DURACION PROMEDIO
df_avg = pd.read_sql(
    f"SELECT Genre.Name AS genero, ROUND(AVG(Track.Milliseconds) / 60000.0, 2) AS promedio_minutos "
    f"FROM Track "
    f"JOIN Genre ON Track.GenreId = Genre.GenreId "
    f"GROUP BY Genre.Name "
    f"HAVING promedio_minutos > 3 "
    f"ORDER BY promedio_minutos DESC",
    con
)

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Canciones encontradas", len(df_search))
col2.metric("Total géneros", len(df_genre))
col3.metric("Artista seleccionado", len(selected_artists))

# PLOT 1
st.header(f"Top {top_n} artistas")
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(df_top["artista"], df_top["total_canciones"])
ax.set_ylabel("Cantidad")
ax.set_title("Artistas con más canciones")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# PLOT 2
st.header("Canciones por género")
if len(df_genre) == 0:
    st.warning("No hay datos para mostrar.")
else:
    top_generos = df_genre.head(10)
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    ax2.bar(top_generos["genero"], top_generos["total"])
    ax2.set_ylabel("Cantidad")
    ax2.set_title("Canciones por género")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    st.pyplot(fig2)
    plt.close(fig2)

# TABLA BUSCADOR
st.header("Buscar canciones")
if len(df_search) == 0:
    st.info("No se encontraron canciones.")
else:
    st.dataframe(df_search, use_container_width=True)

# DURACION PROMEDIO
st.header("Duración promedio por género")
st.dataframe(df_avg, use_container_width=True)

# RAW DATA
st.header("Vista previa de datos")
df_raw = pd.read_sql(
    f"SELECT Track.Name AS cancion, Artist.Name AS artista, Genre.Name AS genero "
    f"FROM Track "
    f"JOIN Album ON Track.AlbumId = Album.AlbumId "
    f"JOIN Artist ON Album.ArtistId = Artist.ArtistId "
    f"JOIN Genre ON Track.GenreId = Genre.GenreId "
    f"LIMIT 50",
    con
)
st.dataframe(df_raw, use_container_width=True)

# HALLAZGOS
st.header("Hallazgos")
st.write("- Rock es uno de los géneros con más canciones.")
st.write("- Algunos artistas tienen muchas más canciones que otros.")
st.write("- Hay canciones con duración bastante larga.")
st.write("- El buscador ayuda a encontrar canciones rápidamente.")