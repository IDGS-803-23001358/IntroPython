

from  flask  import Flask, render_template, request
from flask import flash
from flask_wtf.csrf import CSRFProtect
import forms

app = Flask(__name__)
app.secret_key="clave secreta"
csrf=CSRFProtect()
@app.route('/index')
def index():
    titulo= "IDGS803. Flask"
    lista= ["pedro","mario", "juan"]
    return render_template("index html",titulo=titulo, lista=lista )
@app.route("/alumnos")
def alumnos():
    return render_template("alumnos.html") 
@app.route("/usuarios",methods=['GET', 'POST'])
def usuarios():
    mat=0
    nom=''
    apa=''
    ama=''
    correo=''
    usuario_class=forms.UserForm(request.form)
    if request.method=='POST' and usuario_class.validate():
       mat=usuario_class.matricula.data    
       nom=usuario_class.nombre.data 
       apa=usuario_class.apaterno.data  
       ama=usuario_class.amaterno.data 
       correo=usuario_class.email.data 
    return render_template("usuarios.html",form=usuario_class,mat=mat,nom=nom,apa=apa,ama=ama,correo=correo) 
@app.route('/hola')
def hola():
    return "Hello, hola"
@app.route("/user/<string:user>")
def user(user):
         return f"hello, {user}|"
@app.route("/numero/<int:n>")
def numero(n):
     return f"El numero es: {n}"
@app.route("/user/<int:id>/<string:username>")

@app.route("/operaBas")
def operas1():
   return render_template('OperaBas.html')    
@app.route("/resultado", methods=['GET', 'POST']) 
def resultado():
     n1=request.form.get('n1')
     n2=request.form.get
csrf.init_app(app)    
app.run(debug=True)
if __name__ == '__main__':
   app.run(debug=True)

               



