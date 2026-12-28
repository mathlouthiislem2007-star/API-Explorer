from api_client import get_apis
from data_manager import save_apis
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import webbrowser


class APIExplorerApp:

    def __init__(self, root, apis):
        self.root = root
        self.apis = apis

        self.root.title("API Explorer")
        self.root.geometry("900x600")

        self.create_interface()
        self.display_apis(self.apis)

    def create_interface(self):
        # Titre
        title = tk.Label(
            self.root,
            text="API EXPLORER",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        # Zone de recherche
        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Rechercher une API :"
        ).pack(side=tk.LEFT, padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            width=40
        )
        self.search_entry.pack(side=tk.LEFT, padx=5)

        search_button = tk.Button(
            search_frame,
            text="Rechercher",
            command=self.search_apis
        )
        search_button.pack(side=tk.LEFT, padx=5)

        # Liste des APIs
        content_frame = tk.Frame(self.root)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.api_list = tk.Listbox(
            content_frame,
            width=35,
            font=("Arial", 10)
        )
        self.api_list.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        self.api_list.bind(
            "<<ListboxSelect>>",
            self.show_details
        )

        # Informations détaillées
        self.details = tk.Text(
            content_frame,
            width=65,
            height=20,
            font=("Arial", 10),
            wrap=tk.WORD
        )
        self.details.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=15
        )

        # Bouton documentation
        self.doc_button = tk.Button(
            self.root,
            text="Ouvrir la documentation",
            command=self.open_documentation
        )

        # Zone des boutons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Ajouter une API",
            command=self.add_api
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            button_frame,
            text="Actualiser",
            command=self.refresh_apis
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            button_frame,
            text="Quitter",
            command=self.root.destroy
        ).pack(side=tk.LEFT, padx=5)

        self.doc_button.pack(pady=10)

    def display_apis(self, apis):
        self.api_list.delete(0, tk.END)

        for api in apis:
            self.api_list.insert(
                tk.END,
                api.get("name", "Sans nom")
            )

    def search_apis(self):
        keyword = self.search_entry.get().lower().strip()

        if not keyword:
            self.display_apis(self.apis)
            return

        results = [
            api for api in self.apis
            if keyword in api.get("name", "").lower()
            or keyword in api.get("provider", "").lower()
        ]

        self.display_apis(results)

        if not results:
            messagebox.showinfo(
                "Recherche",
                "Aucune API trouvée."
            )

    def add_api(self):

        name = simpledialog.askstring(
            "Ajouter une API",
            "Nom de l'API :"
        )

        if not name or not name.strip():
            return

        description = simpledialog.askstring(
            "Ajouter une API",
            "Description :"
        )

        new_api = {
            "name": name.strip(),
            "provider": "Ajout manuel",
            "description": description or "Non précisée",
            "version": "Inconnue",
            "documentation": "",
            "price": "Non précisé",
            "authentication": "À vérifier"
        }

        self.apis.append(new_api)

        if save_apis(self.apis):
            self.display_apis(self.apis)

            messagebox.showinfo(
                "Succès",
                "API ajoutée et sauvegardée avec succès !"
            )

        else:
            self.apis.pop()

            messagebox.showerror(
                "Erreur",
                "Impossible de sauvegarder l'API."
            )

        messagebox.showinfo(
            "Succès",
            "API ajoutée avec succès !"
        )


    def refresh_apis(self):

        new_apis = get_apis()

        if not new_apis:
            messagebox.showwarning(
                "Attention",
                "Impossible de récupérer les API."
            )
            return

        self.apis = new_apis

        if save_apis(self.apis):
            self.display_apis(self.apis)

            messagebox.showinfo(
                "Succès",
                "Liste des API actualisée !"
            )
        else:
            messagebox.showerror(
                "Erreur",
                "Impossible de sauvegarder les données."
            )

    def show_details(self, event):
        selection = self.api_list.curselection()

        if not selection:
            return

        selected_name = self.api_list.get(selection[0])

        api = next(
            (
                item for item in self.apis
                if item.get("name") == selected_name
            ),
            None
        )

        if api is None:
            return

        self.details.delete("1.0", tk.END)

        information = (
            f"Nom : {api.get('name', '')}\n\n"
            f"Fournisseur : {api.get('provider', '')}\n\n"
            f"Description : {api.get('description', '')}\n\n"
            f"Version : {api.get('version', '')}\n\n"
            f"Prix : {api.get('price', 'Non précisé')}\n\n"
            f"Authentification : "
            f"{api.get('authentication', 'À vérifier')}\n\n"
            f"Documentation : "
            f"{api.get('documentation', '')}"
        )

        self.details.insert(tk.END, information)

    def open_documentation(self):
        selection = self.api_list.curselection()

        if not selection:
            messagebox.showwarning(
                "Attention",
                "Sélectionnez une API d'abord."
            )
            return

        selected_name = self.api_list.get(selection[0])

        api = next(
            (
                item for item in self.apis
                if item.get("name") == selected_name
            ),
            None
        )

        if api and api.get("documentation"):
            webbrowser.open(api["documentation"])
        else:
            messagebox.showinfo(
                "Documentation",
                "Aucun lien disponible."
            )
