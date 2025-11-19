import openrouteservice

# Substitua pela sua chave do HeiGIT
client = openrouteservice.Client(key="SUA_CHAVE_AQUI")

# Define duas localizações (longitude, latitude)
coords = [[-46.633308, -23.55052], [-46.670172, -23.558804]]  # São Paulo → Pinheiros

# Faz a requisição de rota
route = client.directions(
    coordinates=coords,
    profile='driving-car',
    format='geojson'
)

# Mostra o tempo e distância
summary = route['features'][0]['properties']['summary']
print("Distância (km):", summary['distance'] / 1000)
print("Tempo (min):", summary['duration'] / 60)
