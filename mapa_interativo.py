import pandas as pd
import plotly.express as px

# 1. Crie um dicionário com os dados
data_capitais = {
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Salvador', 'Brasília', 'Manaus', 'Curitiba'],
    'Lat': [-23.5505, -22.9068, -12.9777, -15.7942, -3.1190, -25.4339],
    'Lon': [-46.6333, -43.1729, -38.5016, -47.8825, -60.0217, -49.2699],
    'Populacao milhões': [12.3, 6.7, 2.9, 3.0, 2.2, 1.9]
}

# 2. Transforme o dicionário em um DataFrame do Pandas
df_capitais = pd.DataFrame(data_capitais)

# 3. Verifique se deu certo!
print("Seu DataFrame de Capitais:")
print(df_capitais)

# 4. Crie o gráfico de mapa de pontos
fig = px.scatter_mapbox(
    df_capitais,
    lat="Lat",            # 1. A coluna que tem a Latitude
    lon="Lon",            # 2. A coluna que tem a Longitude
    size="Populacao milhões",  # 3. A coluna que define o TAMANHO do círculo
    color="Cidade",       # 4. A coluna que define a COR (aqui, cada cidade terá uma cor)
    hover_name="Cidade",  # 5. O que aparece quando você passa o mouse em cima
)

# --- Configurações do Mapa ---
fig.update_layout(
    mapbox_style="carto-positron",  # Um estilo de mapa "limpo". Tente mudar para "open-street-map" depois!
    mapbox=dict(
        zoom=3.5,                       # O nível de zoom inicial
        center={"lat": -14.235, "lon": -51.925},  # Onde o mapa deve centralizar (centro do Brasil)
    ),
    title="Capitais do Brasil e suas Populações",
    margin={"r":0,"t":50,"l":0,"b":0}
)


fig.write_html("mapa_capitais.html")
print("Mapa salvo como mapa_capitais.html")
