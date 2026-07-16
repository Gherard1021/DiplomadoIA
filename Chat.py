import os
import warnings
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import time

# Espera 2 segundos sin procesar

warnings.filterwarnings("ignore")

# 🔐 Cargar variables desde el archivo .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("❌ No se encontró OPENAI_API_KEY en el archivo .env")

# 🤖 Configuración del modelo OpenRouter
llm = ChatOpenAI(
    openai_api_base="https://openrouter.ai/api/v1",
    openai_api_key=os.environ["OPENAI_API_KEY"],
    model_name="openai/gpt-oss-20b:free",
    temperature=0.7,
)

# 🗨️ Bucle de chat básico
print("💬 Chatbot Mistral vía OpenRouter (escribe 'salir' para terminar)\n")

Meta_promt = "Tienes la responsabilidad de identificar si el usuario quiere sumar o restar: Si el usuario quiere sumar, responde con 'Suma' y si quiere restar, responde con 'Resta'. Si no es ninguna de las dos y no has detectado la intencionalidad del mensaje del usuario, guialo mediante preguntas hasta que se aclare la intencionalidad del mensaje. No respondas nada más que 'Suma' o 'Resta' y no hagas ninguna operación matematica, solo responde con 'Suma' o 'Resta'."
Memo = ''
while True:
    user_input = input("👤 Tú: ")
    if user_input.lower() in ["salir", "exit", "quit"]:
        print("👋 Hasta luego.")
        break

    try:
        response = llm.invoke([HumanMessage(content='Memoria del chat:' + Memo + 'Condiciones' + Meta_promt + 'Usuario' + user_input)])
        #print('Memoria del chat:' + Memo + 'Condiciones' + Meta_promt + 'Usuario' + user_input)
        try:
            # Si es un AIMessage (objeto de mensaje)
            print(f"🤖 Bot: {response.content.strip()}\n")
            Memo = Memo + user_input + response.content.strip()
            time.sleep(2)
        except AttributeError:
            # Si es un dict o lista de mensajes (caso nuevo en langchain_openai)
            if isinstance(response, dict) and "content" in response:
                print(f"🤖 Bot: {response['content'].strip()}\n")
            elif isinstance(response, list) and len(response) > 0:
                print(f"🤖 Bot: {response[0].content.strip()}\n")
            else:
                print(f"🤖 Bot: {response}\n")

    except Exception as e:
        print(f"❌ Error: {e}\n")


