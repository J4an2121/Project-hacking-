 #Importas la librería requests para hacer peticiones HTTP.
from dotenv import load_dotenv
import os
from googlesearch import GoogleSearch



#Cargamos las variables en el entorno
load_dotenv()

#Leemos la clave API (MAX.100 PETICIONES /DIA
API_KEY_GOOGLE = os.getenv("API_KEY_GOOGLE")

#leemos el ID del motor de búsqueda
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")


#query = 'filetype:sql "MySQL dump" (pass|password|passwd|pwd)'  # Aquí puedes cambiar la consulta para probar diferentes dorks.
query = "juan esteban david"
gsearch = GoogleSearch(API_KEY_GOOGLE, SEARCH_ENGINE_ID)
resultados = gsearch.search(query)
print(resultados)

#Tu código en sí es seguro y legal siempre que lo uses con fines educativos o para proyectos propios. El riesgo aparece cuando lo aplicas a buscar información sensible de terceros,

# porque ya entraría en el terreno de la ciberdelincuencia.


#usar esto para concientizar a tu equipo?

#ensaje claro: Este mismo código es legal porque usamos la API oficial de Google.

#iesgo: Si en lugar de buscar tu nombre (juan esteban david) buscas con un Google Dork como: query = "filetype:xls password"

# Concientización:

# La información que publicamos en internet puede ser encontrada fácilmente.

# Un hacker no necesita ser un genio, solo usar búsquedas avanzadas.

# Por eso, debemos ser cuidadosos con lo que compartimos y con la seguridad de nuestros sistemas.


#“Este código hace una búsqueda en Google automáticamente.
#  Lo usamos de manera legal para practicar, pero si cambiamos la búsqueda y empezamos a buscar 
# cosas como contraseñas, archivos internos o paneles de administración, 
# ya estaríamos haciendo hacking ilegal. La idea es entender que la información en internet es más
#  visible de lo que pensamos, y que debemos protegernos para que nadie encuentre datos sensibles de
#  nuestra empresa o de nosotros mismos.