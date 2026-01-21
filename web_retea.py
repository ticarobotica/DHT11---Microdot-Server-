from machine import Pin, SoftI2C
from time import sleep
import network
from microdot import Microdot
import dht, ssd1306


i2c=SoftI2C(sda=Pin(21), scl=Pin(22), freq=100000)
oled=ssd1306.SSD1306_I2C(128, 64, i2c)

pin_dht=Pin(17, Pin.IN)
senzor_dht=dht.DHT11(pin_dht)

continut="""
    <!DOCTYPE html>
    <meta http-equiv="refresh" content="10">
    <html>
        <head>
            <title> Pagina senzor de temperatura DHT11 </title>
        </head>
        <body>
            <p>
                <h1 align="center"> Datele culese de la senzor : </h1>
                <h2 align="center"> Temperatura : {dht_temp} </h2>
                <h2 align="center"> Umiditatea : {dht_humi} </h2>
            </p>
        </body>
    </html>
    """


def conectare_retea(nume, parola):
    ap_if=network.WLAN(network.AP_IF)
    ap_if.active(True)
    ap_if.config(essid=nume, password=parola,authmode=3, channel=4, hidden=0)
    return ap_if.ifconfig()[0]

def get_DHT(senzor_dht):
    senzor_dht.measure()
    return senzor_dht.temperature(), senzor_dht.humidity()


def afisare_oled(t,u):
    oled.text("Temp = "+str(t),1,1)
    oled.text("Humi = "+str(u),1,10)
    oled.show()
    sleep(1)
    oled.fill(0)


ip=conectare_retea("Microdot_WEB","12345678")
print("IP=",ip)
t,u=get_DHT(senzor_dht)
afisare_oled(t,u)


app=Microdot()

@app.route('/')
def index(request):
    t,u=get_DHT(senzor_dht)
    afisare_oled(t,u)
    raspuns=continut.format(dht_temp=t, dht_humi=u)
    return raspuns, {'Content-type':'text/html'}

try:
    app.run(port=80)
except KeyboardInterrupt as err:
    print("Bye !")
    
    



