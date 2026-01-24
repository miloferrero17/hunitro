''' Codificacion de diagramas de flujo:
1XX - Hunitro
''' 

def ejecutar_nodo(nodo_id, variables):
    NODOS = {
        100: nodo_100,
        #101: nodo_101,
        #102: nodo_102,
        #103: nodo_103,
        #104: nodo_104
    }
    return NODOS[nodo_id](variables)


#############################################################
# HUNITRO
#############################################################

#############################################################
# Hunitro - Flujo de Relevamiento de Producto
# Codificación: 1XX
#############################################################

def nodo_100(variables):
    """
    Nodo de preguntas de Etapa 1: Producto.
    """
    import app.services.brain as brain
    tx = variables["tx"]
    ctt = variables["ctt"]
    ev = variables["ev"]
    numero_limpio = variables["numero_limpio"]
    contacto = ctt.get_by_phone(numero_limpio)    
    conversation_str = tx.get_open_conversation_by_contact_id(contacto.contact_id)
    conversation_history = variables["conversation_history"]

    #assistant_text = ev.get_assistant_by_event_id(1)
    #print(assistant_text)
    
    '''
    if not assistant_text:
        raise ValueError("El texto del asistente es None. Verificá ev.get_assistant_by_event_id(1).")

    conversation_history.append({
        "role": "assistant",
        "content": assistant_text
    })
    '''

    response_text = brain.ask_openai(conversation_history)
    print(response_text)

    return {
        "nodo_destino": 100,
        "subsiguiente": 1,
        "conversation_str": variables.get("conversation_str", ""),
        "response_text": response_text,
        "group_id": None,
        "question_id": None,
        "result": "Abierta"
    }