import streamlit as st
import pandas as pd

from api_client import obtener_usuarios_api
from database import crear_tabla, guardar_usuarios, consultar_usuarios, eliminar_datos

st.set_page_config(page_title="API_SQLite", page_icon=":guardsman", layout="wide")
crear_tabla()

st.title("API-SQLite")
st.write("Esta aplicacion permite obtener datos de  una api y almcenarlos en una base de ddatos sql")

menu = st.sidebar.selectbox(
    "Seleccione una opcion",
    [
        "inicio",
        "Consumir API",
        "Ver la base de datos",
        "Buscar los usuarios",
        "Eliminar los datos"
    ]
)

if menu =="Inicio":
    st.header("Bienvenido a la aplicacion API-SQLite-STREAMLITE")
    st.write("Esta aplicacion permite obtener datos de una API y almacenarlos en una base datos  SQL")
    st.info("Seleccione una opcion en el menu lateral comenzar a utilizar la aplicacion")

elif menu =="Consumir API":
    st.header("Consumir API publica")
    st.write("API utilizada")
    st.code("https://jsonplaceholder.typicode.com/users")
    
    if st.button("Obtener usuarios de la API"):
        usuarios = obtener_usuarios_api()
        if usuarios:
            guardar_usuarios(usuarios)
            st.success("Usuarios obtenidos y guardados en la base de datos")
            st.json(usuarios[0])
        else:
            st.error("No se pudieron obtener los usuarios de la API")

