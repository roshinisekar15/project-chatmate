from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():

    reply = ""
    user_message = ""

    if request.method == "POST":

        user_message = request.form['message']
        message = user_message.lower()

        # Simple chatbot replies
        if "hello" in message:
            reply = "Hello! How can I help you?"

        elif "hi" in message:
            reply = "Hi there! "

        elif "how are you" in message:
            reply = "I am fine. Thanks for asking!"

        elif "your name" in message:
            reply = "I am Akshaya"

        elif "bye" in message:
            reply = "Goodbye! Have a nice day "

        elif "python" in message:
            reply = "Python is a programming language "

        elif "sql" in message:
            reply = "SQL is used to manage databases."

        elif "html" in message:
            reply = "HTML is used to create webpages."

        elif "10th mark" in message:
            reply=""

        

        else:
            reply = "Sorry, I don't understand that."

    return render_template(
        'index.html',
        reply=reply,
        user_message=user_message
    )


if __name__ == '__main__':
    app.run(debug=True)