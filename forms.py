from wtforms import Form
from wtforms import StringField, IntegerField,PasswordField
from wtforms import EmailField
from wtforms import validators

class Userform(Form):
     matricula=IntegerField('Matricula',[
     validators.DataRequired(message='El campo es requerido'),
     validators.NumberRange(min=2,max=100, message='ingresa valor valido') 
     ])  
     nombre=StringField('Nombre',[
     validators.DataRequired(message='El campo es requerido'),
     validators.length(min=4, max=10, message='ingrese nombre valido')])
     apaterno=StringField('Apaterno',[
     validators.DataRequired(message='El campo es requerido')])
     amaterno=StringField('Amaterno',[
     validators.DataRequired(message='El campo es requerido')])
     email=EmailField('correo',[
     validators.DataRequired(message='El campo es requerido')])


