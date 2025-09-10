import requests
from dotenv import load_dotenv
import os
import pandas as pd  # Para exportar resultados

class GoogleSearch:
    def __init__(self, api_key, engine_id):
        self.api_key = api_key
        self.engine_id = engine_id

    def search(self, query, start_page=1, pages=1, lang="lang_es"):
        """ Realiza una búsqueda en Google utilizando la API """
        final_results = []
        results_per_page = 10  # Google devuelve hasta 10 resultados por página
        for page in range(pages):
            start_index = (start_page - 1) * results_per_page + 1 + (page * results_per_page)
            URL = (
                f"https://www.googleapis.com/customsearch/v1?"
                f"key={self.api_key}&cx={self.engine_id}&q={query}&start={start_index}&lr={lang}"
            )
            response = requests.get(URL)
            if response.status_code == 200:
                data = response.json()
                results = data.get("items", [])
                cresults = self.custom_results(results, query)
                final_results.extend(cresults)
            else:
                print(f"Error en la petición {page}: HTTP {response.status_code}")
                break
        return final_results

    def custom_results(self, results, query):
        """ Procesa y devuelve los resultados de la búsqueda """
        custom_results = []
        for r in results:
            cresult = {
                "query": query,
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

API_KEY_GOOGLE = os.getenv("API_KEY_GOOGLE")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")

# Lista de dorks para concientización
queries = [
    'filetype:pdf "confidencial"',   # Documentos PDF que contienen la palabra "confidencial"
    'intitle:"index of" backup'      # Directorios expuestos con respaldos
]

gsearch = GoogleSearch(API_KEY_GOOGLE, SEARCH_ENGINE_ID)

# Guardamos todos los resultados en una lista
todos_resultados = []
for query in queries:
    print(f"\n🔎 Ejecutando búsqueda: {query}")
    resultados = gsearch.search(query, pages=1)  # puedes aumentar `pages` a 2 o 3 si quieres más resultados
    todos_resultados.extend(resultados)

# Convertimos a DataFrame
df = pd.DataFrame(todos_resultados)

# Guardamos en Excel o CSV
df.to_csv("resultados_dorks.csv", index=False, encoding="utf-8-sig")

print("\n✅ Resultados guardados en 'resultados_dorks.csv'")
