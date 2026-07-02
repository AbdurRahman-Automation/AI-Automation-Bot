from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    # Customer ka message parhna
    incoming_msg = request.values.get('Body', '').lower()
    response = MessagingResponse()
    msg = response.message()

    # Automatic Jawab ki Logic
    if 'hi' in incoming_msg or 'hello' in incoming_msg:
        msg.body("Khushamdeed! Easy Shopping Hub mein aapka swagat hai. 🛍️\n\nOrder karne ke liye 'ORDER' likhein.")
    elif 'order' in incoming_msg:
        msg.body("Ji zaroor! Apka Order book karne ke liye apna **Naam**, **Address** aur **Product** likh kar bhejiye.")
    else:
        msg.body("Shukriya! Hamara numainda jald aap se rabta karega.")

    return str(response)

if __name__ == "__main__":
    app.run(port=5000)
