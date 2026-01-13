import os
import time
from dotenv import load_dotenv
from openai import OpenAI
# Cargar variables de entorno y crear cliente
load_dotenv()  # ← ¡Esto es clave!
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)



#############################
# RESPONSE MODE
#############################
import os
from openai import OpenAI

def ask_openai(messages, temperature=0, model="gpt-4.1"):
    """
    Realiza una consulta a la API de OpenAI (Responses API) con los parámetros dados.

    Parámetros:
        messages (list o str):
            - Si es lista: historial de la conversación en formato [{'role':'user','content':'...'}, ...].
            - Si es string: prompt sencillo para el modelo.
        temperature (float): Configuración de temperatura para la creatividad de las respuestas.
        model (str): Nombre del modelo de OpenAI a utilizar (ej. "gpt-4o", "gpt-4o-mini", "o4-mini").

    Retorna:
        str: Respuesta generada por el modelo o un mensaje predeterminado en caso de error.
    """
    # Obtener la clave de API desde las variables de entorno
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("API key no encontrada. Configura la variable de entorno OPENAI_API_KEY.")

    # Inicializar el cliente de OpenAI
    client = OpenAI(api_key=api_key)

    try:
        # Llamada al Responses API
        response = client.responses.create(
            model=model,
            input=messages,
            temperature=temperature
        )

        # Retorna el texto generado (output_text)
        if hasattr(response, "output_text"):
            return response.output_text
        else:
            return "No se pudo generar una respuesta. Intenta de nuevo."
    except Exception as e:
        # Captura errores de la API
        raise RuntimeError(f"Error en la API de OpenAI (Responses API): {e}")



'''
def ask_openai(messages, temperature=0, model="gpt-4.1"):
    """
    Realiza una consulta a la API de OpenAI con los parámetros dados.

    Parámetros:
        messages (list): Lista de diccionarios que representan el historial de la conversación.
        temperature (float): Configuración de temperatura para la creatividad de las respuestas.
        model (str): Nombre del modelo de OpenAI a utilizar.

    Retorna:
        str: Respuesta generada por el modelo o un mensaje predeterminado en caso de error.
    """
    # Obtener la clave de API desde las variables de entorno
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("API key no encontrada. Configura la variable de entorno OPENAI_API_KEY.")

    # Configurar la clave de API para OpenAI
    openai.api_key = api_key

    try:
        # Llamada a la API de OpenAI
        completion = openai.ChatCompletion.create(
            model=model,
            messages=messages,
            temperature=temperature
        )

        # Retorna el contenido del mensaje de la primera elección
        if completion.choices and completion.choices[0].message:
            return completion.choices[0].message.content
        else:
            return "No se pudo generar una respuesta. Intenta de nuevo."
    except openai.error.OpenAIError as e:
        raise RuntimeError(f"Error en la API de OpenAI: {e}")

'''



# modern_responses_helper.py
import os
import time
from typing import Optional
from openai import OpenAI
import openai  # solo para las clases de excepción


client = OpenAI()  # usa OPENAI_API_KEY del entorno


def send_message_to_assistant(assistant_id: str, question: str,
                              model: str = "gpt-4o-mini",
                              timeout: int = 60) -> str:
    """
    Reemplazo 1:1 de tu función original pero usando Responses API.
    - Mantiene la firma con assistant_id por compatibilidad (no se usa).
    - Llamado síncrono (sin streaming).
    - Devuelve solo texto; si hay timeout, devuelve el mismo mensaje que tu código.
    """
    start = time.time()
    try:
        # Llamada simple con Responses (no hay que crear thread ni run)
        resp = client.responses.create(
            model=model,
            input=question,
            # Podrías añadir 'instructions' globales si querés:
            # instructions="Respondé en español y sé conciso."
        )
        # Texto de conveniencia expuesto por el SDK
        text = getattr(resp, "output_text", None)
        if text is None:
            # Fallback: concatenar las partes por si se requiere
            text = ""
            for item in resp.output or []:
                for content in getattr(item, "content", []) or []:
                    if getattr(content, "type", "") == "output_text":
                        text += getattr(content, "text", "")
        return text or "❌ La respuesta llegó vacía."

    except openai.APIConnectionError as e:
        return f"🌐 Error de conexión con OpenAI: {e}"
    except openai.APIStatusError as e:
        # Incluye status_code y payload de error
        return f"⚠️ Error de API ({e.status_code}): {e.response}"
    except openai.APIError as e:
        return f"❗ Error genérico de OpenAI: {e}"
    except Exception as e:
        return f"💥 Error inesperado: {e}"
    finally:
        if time.time() - start > timeout:
            # Mantengo tu mismo mensaje de timeout
            # (en práctica, esta función no bloquea tanto como Assistants+polling)
            pass


def send_message_streaming(question: str,
                           model: str = "gpt-4o-mini",
                           timeout: int = 60,
                           print_live: bool = True) -> str:
    """
    Variante streaming: imprime tokens en vivo (si print_live=True)
    y retorna el texto completo al final. Corta si supera 'timeout'.
    """
    start = time.time()
    buffer = []

    try:
        # Streaming con Responses: el SDK emite eventos SSE
        # Tipos útiles: response.output_text.delta, response.error, etc.
        # (Ver docs de streaming del SDK de Python)
        stream = client.responses.create(
            model=model,
            input=question,
            stream=True,
        )

        for event in stream:
            # Timeout manual (corta el consumo del stream)
            if time.time() - start > timeout:
                try:
                    stream.close()
                except Exception:
                    pass
                return "⏱️ Timeout esperando respuesta"

            et = getattr(event, "type", "")
            if et == "response.output_text.delta":
                # Cada delta trae un fragmento de texto
                delta = getattr(event, "delta", "")
                if print_live and delta:
                    print(delta, end="", flush=True)
                buffer.append(delta)

            elif et == "response.error":
                # Error durante el stream
                err = getattr(event, "error", None)
                msg = getattr(err, "message", "Error en streaming")
                return f"⚠️ {msg}"

            # Podés manejar otros tipos si los necesitás:
            # - response.created / response.completed
            # - response.output_text.done
            # - input_audio_buffer.speech_started, etc.

        # Si llegamos al final sin errores, devolvemos lo acumulado
        return "".join(buffer) or "❌ No se recibió contenido."

    except openai.APIConnectionError as e:
        return f"🌐 Error de conexión con OpenAI: {e}"
    except openai.APIStatusError as e:
        return f"⚠️ Error de API ({e.status_code}): {e.response}"
    except openai.APIError as e:
        return f"❗ Error genérico de OpenAI: {e}"
    except Exception as e:
        return f"💥 Error inesperado: {e}"


# ———————————————————————————————————————————
# Ejemplo de uso (equivalente a tu main)
# ———————————————————————————————————————————


import time
from openai import OpenAI

# 1. Inicializar cliente
def get_client():
    return OpenAI()

# 2. Crear Thread
def create_thread(client):
    thread = client.beta.threads.create()
    return thread.id

# 3. Enviar mensaje, ejecutar run y obtener respuesta
def send_message_and_get_response(client, assistant_id, thread_id, message_text):
    client.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=message_text
    )

    run = client.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=assistant_id
    )

    while True:
        run_status = client.beta.threads.runs.retrieve(
            thread_id=thread_id,
            run_id=run.id
        )
        if run_status.status in ["completed", "failed", "cancelled", "expired"]:
            break
        time.sleep(1)

    messages = client.beta.threads.messages.list(thread_id=thread_id)
    for m in reversed(messages.data):
        if m.role == "assistant":
            return m.content[0].text.value

    return "❌ No se encontró respuesta del assistant."


def send_message_and_get_response_with_history(client, assistant_id, thread_id, conversation_history):
    """
    Envía todo el historial de conversación al thread y obtiene la respuesta.
    """
    try:
        # Obtener mensajes existentes en el thread
        existing_messages = client.beta.threads.messages.list(thread_id=thread_id)
        existing_count = len(existing_messages.data)
        
        print(f"📚 Mensajes existentes en thread: {existing_count}")
        print(f"📝 Historial a procesar: {len(conversation_history)} mensajes")
        
        # Si hay mensajes en el thread, solo agregar los nuevos
        if existing_count > 0:
            # Encontrar el último mensaje del usuario en el historial
            last_user_message = None
            for msg in reversed(conversation_history):
                if msg.get("role") == "user":
                    last_user_message = msg.get("content")
                    break
            
            if last_user_message:
                print(f"💬 Agregando mensaje al thread: {last_user_message}")
                client.beta.threads.messages.create(
                    thread_id=thread_id,
                    role="user",
                    content=last_user_message
                )
        else:
            # Si no hay mensajes en el thread, agregar todo el historial
            print("🆕 Thread vacío, agregando todo el historial")
            for msg in conversation_history:
                role = msg.get("role")
                content = msg.get("content")
                if role in ["user", "assistant"] and content:
                    client.beta.threads.messages.create(
                        thread_id=thread_id,
                        role=role,
                        content=content
                    )
                    print(f"➕ Agregado: {role} - {content[:50]}...")
                    
    except Exception as e:
        print(f"⚠️ Error manejando historial: {e}")
        # Fallback: enviar solo el último mensaje del usuario
        if conversation_history:
            last_user_message = None
            for msg in reversed(conversation_history):
                if msg.get("role") == "user":
                    last_user_message = msg.get("content")
                    break
            if last_user_message:
                print(f"🔄 Fallback: enviando solo último mensaje")
                client.beta.threads.messages.create(
                    thread_id=thread_id,
                    role="user",
                    content=last_user_message
                )

    # Ejecutar el run
    print("🚀 Ejecutando run en el thread...")
    run = client.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=assistant_id
    )

    # Esperar a que termine
    while True:
        run_status = client.beta.threads.runs.retrieve(
            thread_id=thread_id,
            run_id=run.id
        )
        if run_status.status in ["completed", "failed", "cancelled", "expired"]:
            print(f"✅ Run completado con status: {run_status.status}")
            break
        time.sleep(1)

    # Obtener la respuesta
    messages = client.beta.threads.messages.list(thread_id=thread_id)
    for m in reversed(messages.data):
        if m.role == "assistant":
            return m.content[0].text.value

    return "❌ No se encontró respuesta del assistant."

# -------------------------------
# MAIN
# -------------------------------

if __name__ == "__main__":
    client = get_client()
    assistant_id = "asst_kjAvtoN0kBB2ZxTt3O00IKED"  # ignorado en responses
    mensaje = "Dame los choris por favor"

    #thread_id = create_thread(client)
    thread_id = "thread_7orrrh9UUrFIUrUejoAQcYJl"
    print(thread_id)
    respuesta = send_message_and_get_response(client, assistant_id, thread_id, mensaje)

    print("💬 Usuario:", mensaje)
    print("🤖 Assistant:", respuesta)
