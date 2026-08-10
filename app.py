from flask import Flask, render_template, redirect, url_for, session, request

app = Flask(__name__)

# Clave utilizada para manejar la sesión del jugador
app.secret_key = "ruta-hacia-jesus-clave-secreta"


# =========================================================
# INFORMACIÓN DE LAS ESTACIONES
# =========================================================

estaciones = [
    {
        "id": 1,
        "titulo": "¿Quién es Jesús?",
        "subtitulo": "Conociendo al protagonista de esta historia",
        "icono": "✝️",
        "versiculo": "Juan 14:6",
        "texto_versiculo": "Yo soy el camino, y la verdad, y la vida.",
        "contenido": """
        Jesús no es solo un personaje histórico; Él es el centro de nuestra fe y el corazón de nuestra esperanza. A través de los Evangelios, la Palabra de Dios nos revela su vida, sus enseñanzas, sus milagros y ese amor incondicional con el que nos abraza cada día.
   
        A lo largo de este recorrido iremos descubriendo quién es Jesús y por qué su mensaje ha transformado la vida de tantas personas.
        """,
        "pregunta": "Segun el versiculo ¿Jesús es el camino, la verdad y la ...?",
        "opciones": [
            "Vida",
            "Esperanza",
            "Paz",
            "Maldad"
        ],
        "respuesta": 0
    },

    {
        "id": 2,
        "titulo": "¿Qué es el pecado?",
        "subtitulo": "Entendiendo aquello que nos aleja de Dios",
        "icono": "🧩",
        "versiculo": "Romanos 3:23",
        "texto_versiculo": "Por cuanto todos pecaron, y están destituidos de la gloria de Dios.",
        "contenido": """
        La Biblia presenta el pecado como aquello que rompe nuestra relación con Dios y nos aleja de su voluntad.

        No se trata solamente de cometer errores. El mensaje bíblico también habla de una separación entre Dios y el ser humano que necesita ser restaurada.
        """,
        "pregunta": "Según el mensaje cristiano, ¿quién necesita el perdón de Dios?",
        "opciones": [
            "Solamente algunas personas",
            "Las personas perfectas",
            "Todos necesitamos perdón",
            "Nadie necesita perdón"
        ],
        "respuesta": 2
    },

    {
        "id": 3,
        "titulo": "¿Por qué vino Jesús?",
        "subtitulo": "Una misión basada en el amor",
        "icono": "❤️",
        "versiculo": "Juan 3:16",
        "texto_versiculo": "Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito.",
        "contenido": """
        El mensaje central del Evangelio es que Dios ama a las personas y que Jesús vino para reconciliar al ser humano con Dios.

        La vida de Jesús muestra constantemente compasión, perdón, servicio y amor.
        """,
        "pregunta": "¿Cuál es una de las ideas centrales del mensaje de Jesús?",
        "opciones": [
            "El poder",
            "El amor",
            "La riqueza",
            "La fama"
        ],
        "respuesta": 1
    },

    {
        "id": 4,
        "titulo": "La cruz",
        "subtitulo": "El sacrificio de Jesús",
        "icono": "✝️",
        "versiculo": "Romanos 5:8",
        "texto_versiculo": "Mas Dios muestra su amor para con nosotros, en que siendo aún pecadores, Cristo murió por nosotros.",
        "contenido": """
        Jesús no fue a la cruz por accidente; entregó su vida voluntariamente por cada uno de nosotros. Su muerte y resurrección son la prueba suprema del amor de Dios y del inmenso sacrificio que hizo para rescatarnos.

        La cruz no representa solamente muerte. También representa perdón, reconciliación y esperanza.
        """,
        "pregunta": "¿Qué representa la cruz dentro del mensaje cristiano?",
        "opciones": [
            "Solamente sufrimiento",
            "Poder político",
            "Amor, sacrificio y perdón",
            "Una historia sin significado"
        ],
        "respuesta": 2
    },

    {
        "id": 5,
        "titulo": "La resurrección",
        "subtitulo": "La historia no terminó en la cruz",
        "icono": "🌅",
        "versiculo": "Mateo 28:6",
        "texto_versiculo": "No está aquí, pues ha resucitado, como dijo.",
        "contenido": """
        La resurrección es el pilar y la victoria de nuestra fe.

        Los Evangelios nos anuncian la mayor noticia de la historia: Jesús derrotó a la muerte y resucitó al tercer día. u victoria nos regala vida eterna, llena nuestros corazones e esperanza y nos demuestra que en Dios siempre hay un nuevo comienzo.
        """,
        "pregunta": "¿Qué representa la resurrección para la fe cristiana?",
        "opciones": [
            "Derrota",
            "Esperanza y vida nueva",
            "El final de todo",
            "Una historia secundaria"
        ],
        "respuesta": 1
    },

    {
        "id": 6,
        "titulo": "¿Y ahora qué?",
        "subtitulo": "Tu recorrido no tiene que terminar aquí",
        "icono": "🚶",
        "versiculo": "Jeremías 29:13",
        "texto_versiculo": "Y me buscaréis y me hallaréis, porque me buscaréis de todo vuestro corazón.",
        "contenido": """
        Has llegado al final de este pequeño recorrido, pero conocer a Jesús no tiene por qué terminar aquí.

        Puedes continuar leyendo los Evangelios, hablando con otros cristianos, aprendiendo sobre la Biblia y buscando una relación personal con Dios.

        El siguiente paso depende de ti.
        """,
        "pregunta": "¿Qué quieres hacer después de terminar esta ruta?",
        "opciones": [
            "Seguir aprendiendo sobre Jesús",
            "Olvidar todo esto",
            "No quiero hacer nada",
            "Todavía quiero pensar"
        ],
        "respuesta": 0
    }
]


# =========================================================
# INICIO
# =========================================================

@app.route("/")
def inicio():

    # Reiniciar partida
    session.clear()

    session["xp"] = 0
    session["estacion_actual"] = 1
    session["completadas"] = []

    return render_template("inicio.html")


# =========================================================
# MAPA
# =========================================================

@app.route("/mapa")
def mapa():

    completadas = session.get("completadas", [])
    xp = session.get("xp", 0)

    return render_template(
        "mapa.html",
        estaciones=estaciones,
        completadas=completadas,
        xp=xp
    )


# =========================================================
# ESTACIÓN
# =========================================================

@app.route("/estacion/<int:id>")
def estacion(id):

    if id < 1 or id > len(estaciones):
        return redirect(url_for("mapa"))

    completadas = session.get("completadas", [])

    # La estación 1 siempre está disponible
    # Las siguientes requieren completar la anterior
    if id > 1 and (id - 1) not in completadas:
        return redirect(url_for("mapa"))

    estacion_actual = estaciones[id - 1]

    return render_template(
        "estacion.html",
        estacion=estacion_actual,
        xp=session.get("xp", 0),
        completadas=completadas
    )


# =========================================================
# RESPONDER PREGUNTA
# =========================================================

@app.route("/responder/<int:id>", methods=["POST"])
def responder(id):

    if id < 1 or id > len(estaciones):
        return redirect(url_for("mapa"))

    estacion_actual = estaciones[id - 1]

    respuesta = int(request.form.get("respuesta"))

    completadas = session.get("completadas", [])

    # Evitar repetir XP
    primera_vez = id not in completadas

    if respuesta == estacion_actual["respuesta"]:

        if primera_vez:
            session["xp"] = session.get("xp", 0) + 100

            completadas.append(id)
            session["completadas"] = completadas

        return render_template(
            "estacion.html",
            estacion=estacion_actual,
            xp=session.get("xp", 0),
            completadas=completadas,
            correcto=True,
            respuesta_seleccionada=respuesta
        )

    else:

        return render_template(
            "estacion.html",
            estacion=estacion_actual,
            xp=session.get("xp", 0),
            completadas=completadas,
            correcto=False,
            respuesta_seleccionada=respuesta
        )


# =========================================================
# FINAL
# =========================================================

@app.route("/final")
def final():

    completadas = session.get("completadas", [])
    xp = session.get("xp", 0)

    if len(completadas) < len(estaciones):
        return redirect(url_for("mapa"))

    return render_template(
        "final.html",
        xp=xp
    )


# =========================================================
# EJECUTAR
# =========================================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)