import requests
from dotenv import load_dotenv
import os

class GoogleSearch:
    def __init__(self, api_key, engine_id):
        """
        Inicializa nueva instancia de GoogleSearch.

        Args:
            api_key (str): Clave API de Google
            engine_id (str): ID del motor de búsqueda personalizado de Google
        """
        self.api_key = api_key
        self.engine_id = engine_id

    def search(self, query, start_page=1, pages=1, lang="lang_es"):
        """ Realiza una búsqueda en Google utilizando la API """
        final_results = []
        results_per_page = 10  # Google muestra por defecto 10 resultados por página
        for page in range(pages):
            # Calculamos el índice de inicio de cada página
            start_index = (start_page - 1) * results_per_page + 1 + (page * results_per_page)
            URL = (
                f"https://www.googleapis.com/customsearch/v1?"
                f"key={self.api_key}&cx={self.engine_id}&q={query}&start={start_index}&lr={lang}"
            )
            response = requests.get(URL)
            if response.status_code == 200:
                data = response.json()
                results = data.get("items", [])
                cresults = self.custom_results(results)
                final_results.extend(cresults)
            else:
                print(f"Error en la petición {page}: HTTP {response.status_code}")
                break  # Si hay un error, salimos del bucle
        return final_results

    def custom_results(self, results):
        """ Procesa y devuelve los resultados de la búsqueda """
        custom_results = []
        for r in results:
            cresult = {
                "title": r.get("title"),
                "link": r.get("link"),
                "description": r.get("snippet"),
            }
            custom_results.append(cresult)
        return custom_results


# -------------------------
# USO DE LA CLASE
# -------------------------

# Cargar variables de entorno
load_dotenv()

# Leer credenciales desde el .env
API_KEY_GOOGLE = os.getenv("API_KEY_GOOGLE")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")

# Consulta de ejemplo
query = "paula andre gallego cruz"

#query = 'filetype:sql "MySQL dump" (pass|password|passwd|pwd)'  # Aquí puedes cambiar la consulta para probar diferentes dorks.

gsearch = GoogleSearch(API_KEY_GOOGLE, SEARCH_ENGINE_ID)
resultados = gsearch.search(query)

for r in resultados:
    print(r["title"])
    print(r["link"])
    print(r["description"])
    print("-" * 50)