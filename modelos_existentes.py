from openai import OpenAI

# Inicializa el cliente. 
# Por defecto buscará la variable de entorno OPENAI_API_KEY
client = OpenAI()

# Obtener la lista de modelos
modelos = client.models.list()
    
# Imprimir los nombres de los modelos disponibles
print("Modelos disponibles:")
for modelo in modelos:
    print(f"- {modelo.id}")