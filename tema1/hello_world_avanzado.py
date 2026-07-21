from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Configurar el modelo con un nombre válido (por ejemplo, gemini-3.6-flash)
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", temperature=0.7)

# 2. Definir la plantilla del prompt usando el método correcto (from_template)
plantilla = ChatPromptTemplate.from_template(
    "Saludar al usuario con su nombre. \nNombre del usuario: {nombre}\nAsistente"
)

# 3. Crear la cadena combinando el prompt, el modelo y el analizador de salida con el operador pipe | (LCEL)
cadena = plantilla | llm | StrOutputParser()

# Ejemplificar la ejecución de la cadena:
if __name__ == "__main__":
    respuesta = cadena.invoke({"nombre": "Jose"})
    # El StrOutputParser hace que 'respuesta' ya sea una cadena de texto (str) limpia
    print(respuesta)