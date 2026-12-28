
import tkinter as tk

from api_client import get_apis
from data_manager import load_apis, save_apis
from interface import APIExplorerApp


def main():

    #ybdl il donner l 9dom 
    saved_apis = load_apis()

    # yRécupéri il donnee jdod
    online_apis = get_apis()

    # y5tar les données disponibles
    if online_apis:
        apis = online_apis

        for saved_api in saved_apis:
            if saved_api.get("provider") == "Ajout manuel":
                apis.append(saved_api)

        save_apis(apis)
        print("Données mises à jour avec succès.")

    elif saved_apis:
        apis = saved_apis
        print("Mode hors ligne : anciennes données chargées.")

    else:
        apis = []
        print("Aucune donnée disponible.")

    # y7l l'interface graphique
    root = tk.Tk()
    app = APIExplorerApp(root, apis)

    root.mainloop()


if __name__ == "__main__":
    main()
