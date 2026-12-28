import requests

URL = "https://api.apis.guru/v2/list.json"


def get_apis():
    try:
        response = requests.get(URL, timeout=20)
        response.raise_for_status()

        data = response.json()

        apis = []

        for provider, services in data.items():
            for api_name, api_data in services.items():

                versions = api_data.get("versions", {})
                preferred = api_data.get("preferred")

                version_data = versions.get(preferred)

                if not version_data and versions:
                    version_data = next(iter(versions.values()))

                if not version_data:
                    continue

                info = version_data.get("info", {})

                api = {
                    "name": info.get("title", api_name),
                    "provider": provider,
                    "description": info.get(
                        "description", "Aucune description"
                    ),
                    "version": preferred or "Inconnue",
                    "documentation": version_data.get(
                        "swaggerUrl", ""
                    ),
                    "price": "Non précisé",
                    "authentication": "À vérifier"
                }

                apis.append(api)

        return apis

    except requests.exceptions.Timeout:
        print("Erreur : le serveur met trop de temps à répondre.")

    except requests.exceptions.ConnectionError:
        print("Erreur : vérifiez votre connexion Internet.")

    except requests.exceptions.RequestException as error:
        print("Erreur API :", error)

    except ValueError:
        print("Erreur : données reçues non valides.")

    return []