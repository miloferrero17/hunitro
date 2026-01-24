from app.message_p import handle_incoming_message

import os
from dotenv import load_dotenv

# Esto busca el archivo .env y carga las variables
load_dotenv() 

# Ahora esto ya no será None
supabase_url = os.getenv("SUPABASE_URL")
if __name__ == "__main__":
    handle_incoming_message("SOY MONOTRIBUTISTA", "whatsapp:+5491133585362",  0, "", "","", "","",)