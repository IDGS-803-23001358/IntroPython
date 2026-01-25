

from  flask  import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
@app.route("/index")
def index():
    titulo= "IDGS803. Flask"
    lista= ["pedro","mario", "juan"]
    return render_template("index.html",titulo=titulo, lista=lista )
@app.route("/alumnos")
def alumnos():
    return render_template("alumnos.html") 
@app.route("/usuarios")
def usuarios():
    return render_template("usuarios.html") 
@app.route('/hola')
def hola():
    return "Hello, hola"
@app.route("/user/<string:user>")
def user(user ):
         return f"hello, {user}|"
@app.route("/numero/<int:n>")
def numero(n):
     return f"El numero es: {n}"

@app.route("/operas")
def operas():
    return """
        <form>
        <label for="name">Name:</label>
        <input type="text" id="name" name="name" required>
        </br>
        <label for="name">apaterno:</label>
        <input type="text" id="name" name="name" required>
        </form>   
          """

      
@app.route("/operasBas", methods=['GET', 'POST']) 
def operas1():
    res=None
    if request.method =='POST':  
     n1=request.form.get('n1')
     n2=request.form.get('n2')
     if request.form.get('operacion')=='sumar':
        res=float(n1)+float(n2)
     elif request.form.get('operacion')=='restar':
         res=float(n1)-float(n2)
     elif request.form.get('operacion')=='multiplicar':
        res=float(n1)*float(n2)
     elif request.form.get('operacion')=='dividir':
        res=float(n1)/float(n2)
    return render_template('operasBas.html', resultado=res)    
 
       
if __name__ == '__main__':
   app.run(debug=True)

               





               



