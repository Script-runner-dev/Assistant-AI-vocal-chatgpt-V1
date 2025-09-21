import  openai
import  pyttsx3


# Initialiser le moteur vocal
engine = pyttsx3.init()

# Changer la voix
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Essaie voices[1] pour une autre voix

# Modifier la vitesse
engine.setProperty('rate', 150)  # 100 = lent, 200 = rapide

# Crée le client OpenAI avec ta clé API
client = openai.Client(api_key="")
# On prépare une liste de messages (l'historique de la conversation)
messages = [
{"role": "system", "content": "Tu es un assistant sympa."}
]

def parler(reply) : 
    # Initialiser le moteur vocal
    engine = pyttsx3.init()

    # Changer la voix
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Essaie voices[1] pour une autre voix

    # Modifier la vitesse
    engine.setProperty('rate', 150)  # 100 = lent, 200 = rapide
    engine.say(reply)
    engine.runAndWait()



while True:
    # On demande à l'utilisateur de taper un message
    user_input = input("Toi : ")
    if user_input.lower() == "quit":
        break
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages = messages
    )
    reply = response.choices[0].message.content
    print("Bot :", reply)
    parler(reply)
    
    
    
    