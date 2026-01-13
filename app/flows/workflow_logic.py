# workglow_logic.py

def ejecutar_nodo(nodo_id, variables):
    NODOS = {
        600: nodo_600,
        #601: nodo_601,
    }
    return NODOS[nodo_id](variables)


#############################################################
# LMC
#############################################################

def nodo_600(variables):
    """
    Nodo de preguntas de Etapa 1: Producto.
    """
    import app.services.brain as brain
    import builtins
    from app.services.brain import get_client, create_thread, send_message_and_get_response_with_history
    from app.Model.transactions import Transactions
    
    numero_limpio = variables["numero_limpio"]
    body = variables.get("body")
    conversation_history = variables.get("conversation_history", [])
    
    response_text = brain.ask_openai(conversation_history)
    
    return {
        "nodo_destino": 600,
        "subsiguiente": 1,
        "conversation_str": variables.get("conversation_str", ""),
        "response_text": response_text,
        "group_id": None,
        "question_id": None,
        "result": "Abierta"
    }
'''
def nodo_601(variables):
    """
    Nodo de despedida
    """
    import app.services.brain as brain

    tx = variables["tx"]
    ctt = variables["ctt"]
    ev = variables["ev"]
    numero_limpio = variables["numero_limpio"]
    contacto = ctt.get_by_phone(numero_limpio)    
    conversation_str = tx.get_open_conversation_by_contact_id(contacto.contact_id)
    conversation_history = variables["conversation_history"]
       
    response_text = "Muchas gracias, en breve te estaremos contactando para confirmarte el precio y coordinar la entrega"

 
    return {
        "nodo_destino": 600,
        "subsiguiente": 1,
        "conversation_str": variables.get("conversation_str", ""),
        "response_text": response_text,
        "group_id": None,
        "question_id": None,
        "result": "Cerrada"
    }
    '''