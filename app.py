from flask import Flask, render_template, request, jsonify #Importa la llibreria de Flask junt amb alguns extres de flask
import RPi.GPIO as GPIO #Importa la llibreria per poder controlar els ports GPIO de la raspberry
from flask_login import LoginManager #Importa Login Manager de la llibreria de Flask_login
from extensions import db, bcrypt #Importa la base de dades i bcrypt del fitxer extensions.py
from threading import Thread
from time import sleep

app = Flask(__name__) #Declara el nom de la aplicacio Flask
app.config['SECRET_KEY']='Encryption' #Estableix el codi de encripcio de la base de dades
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db' #La ruta de la base de dades

db.init_app(app) #Inicialitza la base de dades
bcrypt.init_app(app) #Inicialitza bcrypt

login_manager = LoginManager(app) #Inicilitza Login Manager
login_manager.login_view ='auth_bp.login' #Declara la ruta de la pagina de inici de sessio

from Auth import auth_bp, User #Importa l'usuari i la plantilla de la pagina de autenticacio de el fitxer Auth.py

def load_user(user_id): #Funcio de carrega de usuari
    return User.query.get(int(user_id))

app.register_blueprint(auth_bp, url_prefix="/auth") #Directori de la pagina de autenticacio

leds = { #Declara tots els leds i el port al que estan
    "led verd": {"pin": 17, "state": False},
    "led groc": {"pin": 22, "state": False},
    "led vermell": {"pin": 2, "state": False},
    "led verd 2": {"pin": 3, "state": False}
}

buttonPins = [14, 15, 23, 18] # declara el port de tots els bottons
delay = 0.1 # fa una pausa de 0.1 segons

GPIO.setmode(GPIO.BCM) #Inicialitza els ports GPIO
for led in leds.values(): #declara cada port al que hi ha un led com de sortida i el para
    GPIO.setup(led["pin"], GPIO.OUT)
    GPIO.output(led["pin"], GPIO.LOW)

for pin in buttonPins: #Inicialitza cada port que hi ha un botó com un port que ha de escoltar per els clicks del botó
    GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

ledStates = [False] * len(leds) #Emagatzema l'estat de tots els leds
buttonStatesOld = [1] * len(buttonPins)

@login_manager.user_loader
def load_user(user_id): #Funcio de carrega de usuari
    return User.query.get(int(user_id))

@app.route("/") #Estableix que els documents linkats a sota estan al mateix directori que l'escript
def index(): #Defineix la ruta de la pagina principal
    return render_template("index.html")

def home():
    return "Welcome to the Homepage! <a href='/templates/login.html'>Login</a> | <a href='/templates/register.html'>Register</a>"

@app.route("/control_leds") #Estableix que la routa dels documents que estan a sota estaran en el subdomini "/control_leds"
def control_leds(): #Carrega la pagina de control de leds i envia a la pagina la informacio sobre l'estat de cada led
    return render_template("ControlLeds.html", leds=leds)

@app.route("/toggle", methods=["POST"]) #Estableix el subdomini de "/toggle" que utilitzarem per apagar i encendre els leds
def toggle(): #Aqui Mirem quan s'ha pitxat botó (fisic o de la pagina) quin s'ha pitxat si el led associat esta parat l'engeguem en cas contrari l'apaguem
    data = request.get_json()
    led_name = data.get("led_name")
    state = data.get("state")
    if led_name in leds and isinstance(state, bool):
        leds[led_name]["state"] = state
        GPIO.output(leds[led_name]["pin"], GPIO.HIGH if state else GPIO.LOW)
        return jsonify({"status": "OK", "led": led_name, "state": state})
    return jsonify({"status": "error", "message": "Invalid LED name or state"}), 400

@app.route("/toggle_all_off", methods=["POST"]) #Definim la funcio de apagar tots els leds
def toggle_all_off():
    for led_name in leds:
        leds[led_name]["state"] = False
        GPIO.output(leds[led_name]["pin"], GPIO.LOW)
    return jsonify({"status": "OK"})

@app.route("/toggle_all_on", methods=["POST"])
def toggle_all_on(): #Definim la funcio de engegar tots els leds
    for led_name in leds:
        leds[led_name]["state"] = True
        GPIO.output(leds[led_name]["pin"], GPIO.HIGH)
    return jsonify({"status": "OK"})

@app.route("/led_status")
def led_status(): #Retorna l'estat de tots els leds
    return jsonify({led: leds[led]["state"] for led in leds})

def button_listener(): #Escolta per veure si algun botó es prem
    while True:
        for i, pin in enumerate(buttonPins):
            buttonState = GPIO.input(pin)
            if buttonState == 0 and buttonStatesOld[i] == 1:
                ledStates[i] = not ledStates[i]
                GPIO.output(leds[list(leds.keys())[i]]["pin"], ledStates[i])
                leds[list(leds.keys())[i]]["state"] = ledStates[i]
            buttonStatesOld[i] = buttonState
        sleep(delay)

if __name__ == '__main__': #Inicialitza la aplicacio
    with app.app_context():
        db.create_all()

    button_thread = Thread(target=button_listener, daemon=True) #Diu al sistema que escolti als botons sempre
    button_thread.start() #Inicialitza l'escolta de botons

    try:
        app.run(host="0.0.0.0", port=5000, debug=True)
    finally:
            GPIO.cleanup()
