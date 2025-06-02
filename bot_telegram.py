# importen totes les llibreries que es necessiten
import requests
import logging
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext, MessageHandler, Filters

# Es configura el loggin del xat
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Establim la url del nostre API (hi ha una API de fons que guarda la informació dels LEDS i té aquesta URL)
API_URL = "http://172.16.251.116:5000/led_status"

# Funció per obtenir l'estat de les LED
def agafar_estat():
    try:
        resposta = requests.get(API_URL)
        if resposta.status_code == 200: #si hi ha el codi 200 vol dir que està funcionant correctament
            return resposta.json() # retorna la informació que hi ha a l'arxiu json (com un full de càlcul) on es guarda l'estat de les llums
        else:
            return {"error": "Error en la sol·licitud (resposta.codil)"}
    except requests.exceptions.RequestException as e: # si el try no funciona saltarà aquí i escriurà quin error hi ha hagut
        return {"error": str(e)}

# Funció perquè retorni la informació quan rebi la comanda "/status"
def estat(update: Update, context: CallbackContext):
    llum_estat = agafar_estat()
    if "error" in llum_estat:
        update.message.reply_text(f"Error al obtenir el estat: {llum_estat['error']}")
    else:
        update.message.reply_text("\n".join([f"{led}: {'Encès' if estat else 'Apagada'}" for led, estat in llum_estat.items()]))

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Benvingut al teu bot assistent de GreenCode! \nPer veure l'estat de les teves llums escriu /estat, només tú pots accedir a la teva informació.\nSi necessites informació d'estalvi o sobre la pàgina web: /estalvi o /web")

def estalvi(update: Update, context: CallbackContext):
    update.message.reply_text("Utilitza bombetes LED: Consumeixen fins a un 80% menys que les tradicionals.\nAprofita la llum natural: Situa les zones de treball prop de les finestres i fes servir miralls per reflectir la llum.\nDesconnectar els aparells en mode standby és essencial per reduir el consum elèctric i evitar el consum fantasma, que pot representar entre el 7% i l'11% de la demanda d'electricitat a la llar. Molts dispositius continuen consumint energia encara que no estiguin en ús, com ara televisors, ordinadors i microones. Aquí és on GreenCode es converteix en la solució perfecta! Amb GreenCode, pots apagar tant llums com electrodomèstics de manera remota des d'una pàgina web, evitant el consum innecessari i reduint la teva factura elèctrica.")

def web (update: Update, context: CallbackContext):
    update.message.reply_text("Aquí tens la nostra pàgina web púbica que parla sobre els seus fundadors, del projecte i el seu desenvolupament: \nhttps://sites.google.com/inspladelestany.cat/equip4/inici")

def main():
    # Token que ens ha donat el botFather quan vam crear
    TOKEN = "7904425230:AAFyGqon9qH60xjIuhUoM3CWpRsgy8Xw6bE"

    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    # Es crea el handler de la comanda "/status"
    dp.add_handler(CommandHandler("estat", estat))

    # Es crea el handler de la comanda "/estalvi"
    dp.add_handler(CommandHandler("estalvi", estalvi))

    # Es crea el handler de la comanda "/web"
    dp.add_handler(CommandHandler("web", web))

    # Es crea el handler de la comanda "/start"
    dp.add_handler(CommandHandler("start", start))

    # Iniciar el bot
    updater.start_polling()
    updater.idle()


if __name__ == "__main__": # condicional per assegurar-se que estic correguents la funció adequada directa (la que li hem assignat)
    main()
