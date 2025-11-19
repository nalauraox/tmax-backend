from fastapi import APIRouter, HTTPException
import openrouteservice

router = APIRouter(prefix="/navigation", tags=["Navegação"])

API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImJiNTFjYTY1NTBlNjQ0OGI5ZGE1ZjI4NzA3MzlmMjJlIiwiaCI6Im11cm11cjY0In0="
client = openrouteservice.Client(key=API_KEY)

@router.get("/route")
def get_route(fromLat: float, fromLng: float, toLat: float, toLng: float):
    try:
        coords = [
            [fromLng, fromLat],   # OpenRouteService exige [lon, lat]
            [toLng, toLat]
        ]

        response = client.directions(
            coordinates=coords,
            profile="driving-car",
            format="geojson",
            instructions=True
        )

        route = response["features"][0]

        # Linha da rota (convertendo para Leaflet [lat, lon])
        geometry = [
            [p[1], p[0]] for p in route["geometry"]["coordinates"]
        ]

        # Instruções (virá uma lista mais completa)
        steps = []
        if "segments" in route["properties"]:
            for seg in route["properties"]["segments"]:
                for step in seg["steps"]:
                    steps.append(step["instruction"])

        distance = route["properties"]["summary"]["distance"]
        duration = route["properties"]["summary"]["duration"]

        return {
            "route": geometry,
            "instructions": steps,
            "distance": round(distance, 2),
            "duration": round(duration, 1)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao calcular rota: {e}")
