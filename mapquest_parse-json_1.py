import urllib.parse
import requests
from deep_translator import GoogleTranslator

main_api = "https://www.mapquestapi.com/directions/v2/route?"
key = "bR51BPD5KRsubfCF2KrF5IxgHA08DNnu"

while True:

    orig = input("\nLugar de inicio (q para salir): ")

    if orig.lower() in ["q", "quit"]:
        print("Programa finalizado.")
        break

    dest = input("Lugar de destino (q para salir): ")

    if dest.lower() in ["q", "quit"]:
        print("Programa finalizado.")
        break

    url = main_api + urllib.parse.urlencode({
        "key": key,
        "from": orig,
        "to": dest,
        "unit": "k"
    })

    print("\nConsultando ruta...")

    json_data = requests.get(url).json()

    json_status = json_data["info"]["statuscode"]

    if json_status == 0:

        print("\n=============================================")
        print(f"Ruta desde {orig} hasta {dest}")

        print(
            "Duración del viaje:",
            json_data["route"]["formattedTime"]
        )

        print(
            "Distancia:",
            "{:.2f} km".format(
                json_data["route"]["distance"]
            )
        )

        if "fuelUsed" in json_data["route"]:

            print(
                "Combustible estimado:",
                "{:.2f} litros".format(
                    json_data["route"]["fuelUsed"]
                )
            )

        print("=============================================")

        for each in json_data["route"]["legs"][0]["maneuvers"]:

            distancia_km = each["distance"]

            instruccion_es = GoogleTranslator(
                source="auto",
                target="es"
            ).translate(each["narrative"])

            print(
                f"{instruccion_es} ({distancia_km:.2f} km)"
            )

        print("=============================================\n")

    else:
        print("Error en la API. Código:", json_status)

    repetir = input(
        "\n¿Desea buscar otra ruta? (si/no): "
    ).lower()

    if repetir not in ["si", "s", "yes", "y"]:
        print("Programa finalizado.")
        break