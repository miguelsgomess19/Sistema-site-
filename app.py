from flask import Flask,render_template,request 

app = Flask (__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'] )
def login():

    user = request.form.get('user')
    password = request.form.get('password')

    if user == "miguel" and password =="1234":
        return "Acesso liberado 😊😊"
    else:
        return "acesso negado"
if __name__== '__main__':
    app.run("0.0.0.0", port=8000)