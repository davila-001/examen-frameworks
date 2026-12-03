from flask import Flask, render_template, request

app = Flask(__name__)

# Preguntas del examen sobre Frameworks
preguntas_opcion = [
    {
        "id": 1,
        "texto": "¿Qué es un framework?",
        "opciones": {"a": "Un tipo de base de datos", "b": "Una estructura y herramientas para agilizar el desarrollo", "c": "Un lenguaje de programación"},
        "respuesta": "b"
    },
    {
        "id": 2,
        "texto": "¿Qué tipo de framework es Flask?",
        "opciones": {"a": "Full Stack", "b": "Microframework", "c": "Framework móvil"},
        "respuesta": "b"
    },
    {
        "id": 3,
        "texto": "¿Cuál de estos es un framework para JavaScript?",
        "opciones": {"a": "React", "b": "Django", "c": "Laravel"},
        "respuesta": "a"
    },
    {
        "id": 4,
        "texto": "¿Framework que usa el lenguaje Python y sigue el patrón MTV?",
        "opciones": {"a": "Laravel", "b": "Django", "c": "Vue"},
        "respuesta": "b"
    },
    {
        "id": 5,
        "texto": "¿Qué significa MVC, un patrón usado en muchos frameworks?",
        "opciones": {"a": "Modelo-Vista-Controlador", "b": "Más-Veloz-Código", "c": "Máquina-Virtual-Componente"},
        "respuesta": "a"
    },
    {
        "id": 6,
        "texto": "¿Cuál es un framework de PHP?",
        "opciones": {"a": "Flask", "b": "Laravel", "c": "Spring"},
        "respuesta": "b"
    },
    {
        "id": 7,
        "texto": "¿Qué ventaja principal nos ofrecen los frameworks?",
        "opciones": {"a": "Hacer el código más largo", "b": "Evitar escribir código desde cero y estandarizar", "c": "Que el programa consuma más memoria"},
        "respuesta": "b"
    },
    {
        "id": 8,
        "texto": "¿Cuál es un framework para aplicaciones móviles?",
        "opciones": {"a": "Flutter", "b": "Laravel", "c": "Flask"},
        "respuesta": "a"
    },
    {
        "id": 9,
        "texto": "¿Quién desarrolló Flask?",
        "opciones": {"a": "Guido van Rossum", "b": "Armin Ronacher", "c": "Taylor Otwell"},
        "respuesta": "b"
    },
    {
        "id": 10,
        "texto": "¿Qué extensión de archivo usamos generalmente para las plantillas en Flask?",
        "opciones": {"a": ".flask", "b": ".html", "c": ".py"},
        "respuesta": "b"
    }
]

preguntas_vf = [
    {"id": 11, "texto": "Un microframework como Flask incluye solo lo esencial y se le agregan funcionalidades según se necesiten.", "respuesta": True},
    {"id": 12, "texto": "Los frameworks solo sirven para crear sitios web.", "respuesta": False},
    {"id": 13, "texto": "Con Jinja2 podemos integrar código Python dentro de nuestras plantillas HTML en Flask.", "respuesta": True},
    {"id": 14, "texto": "Bootstrap es un framework de bases de datos.", "respuesta": False},
    {"id": 15, "texto": "El patrón de diseño ayuda a separar la lógica, los datos y la interfaz.", "respuesta": True}
]

preguntas_completar = [
    {"id": 16, "texto": "Flask está escrito en el lenguaje de programación ____.", "respuesta": "Python"},
    {"id": 17, "texto": "El framework que se utiliza principalmente para crear interfaces de usuario con JavaScript es ____.", "respuesta": "React"},
    {"id": 18, "texto": "Laravel es un framework del lenguaje ____.", "respuesta": "PHP"},
    {"id": 19, "texto": "La plantilla que usamos en Flask se guarda en la carpeta llamada ____.", "respuesta": "templates"},
    {"id": 20, "texto": "Un framework nos ayuda a no reinventar la ____ cada vez que empezamos un proyecto.", "respuesta": "rueda"}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/examen')
def examen():
    return render_template('examen.html', 
                         preguntas_opcion=preguntas_opcion,
                         preguntas_vf=preguntas_vf,
                         preguntas_completar=preguntas_completar)

@app.route('/calificar', methods=['POST'])
def calificar():
    correctas = 0
    
    # Calificar preguntas de opción
    for p in preguntas_opcion:
        resp_usuario = request.form.get(f'p{p["id"]}')
        if resp_usuario == p["respuesta"]:
            correctas += 1
    
    # Calificar verdadero y falso
    for p in preguntas_vf:
        resp_usuario = request.form.get(f'p{p["id"]}')
        resp_usuario = resp_usuario == 'True'
        if resp_usuario == p["respuesta"]:
            correctas += 1
    
    # Calificar completar oraciones
    for p in preguntas_completar:
        resp_usuario = request.form.get(f'p{p["id"]}', '').strip().lower()
        if resp_usuario == p["respuesta"].lower():
            correctas += 1
    
    # Cálculo de calificación
    totales = 20
    incorrectas = totales - correctas
    
    # Regla: valor total 2 puntos. Por cada 2 malas, baja 0.2
    calificacion = 2.0 - (incorrectas // 2) * 0.2
    calificacion = max(0.0, round(calificacion, 2))
    
    return render_template('resultados.html', 
                         correctas=correctas,
                         incorrectas=incorrectas,
                         calificacion=calificacion)

if __name__ == '__main__':
    app.run(debug=True)
