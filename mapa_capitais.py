import pandas as pd
import plotly.express as px

# 1. Crie um dicionário com os dados
data_capitais = {
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Salvador', 'Brasília', 'Manaus', 'Curitiba'],
    'Lat': [-23.5505, -22.9068, -12.9777, -15.7942, -3.1190, -25.4339],
    'Lon': [-46.6333, -43.1729, -38.5016, -47.8825, -60.0217, -49.2699],
    'Populacao milhões': [12.3, 6.7, 2.9, 3.0, 2.2, 1.9]
}

# 2. Transforme o dicionário em um DataFrame
df_capitais = pd.DataFrame(data_capitais)
print("Seu DataFrame de Capitais:")
print(df_capitais)

# 3. Crie o gráfico de mapa de pontos
fig = px.scatter_mapbox(
    df_capitais,
    lat="Lat",
    lon="Lon",
    size="Populacao milhões",
    color="Cidade",
    hover_name="Cidade",
)

# 4. Configurações do mapa
fig.update_layout(
    mapbox_style="carto-positron",
    mapbox=dict(
        zoom=3.5,
        center={"lat": -14.235, "lon": -51.925},
    ),
    title="Capitais do Brasil e suas Populações",
    margin={"r":0,"t":50,"l":0,"b":0}
)

# 5. Mostre ou salve o mapa
fig.write_html("mapa_capitais.html")
print("Mapa salvo como mapa_capitais.html — abra no navegador para visualizar.")
