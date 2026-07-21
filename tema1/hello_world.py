from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0.7)

pregunta = "¿en que año llego el ser humano a la luna por primera vez?"
print("Pregunta:", pregunta)

respuesta = llm.invoke(pregunta)

# Extraer el texto si la respuesta es una lista de bloques
if isinstance(respuesta.content, list):
    contenido = "".join([block.get("text", "") for block in respuesta.content if isinstance(block, dict) and block.get("type") == "text"])
else:
    contenido = respuesta.content

print("Respuesta del modelo:", contenido)

