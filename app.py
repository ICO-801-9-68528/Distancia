from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calcular_distancia():
    resultado = None
    # Valores por defecto basados en tu PDF (-4, -3) y (2, 5)
    x1, y1 = -4, -3
    x2, y2 = 2, 5

    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            x1 = float(request.form['x1'])
            y1 = float(request.form['y1'])
            x2 = float(request.form['x2'])
            y2 = float(request.form['y2'])
            
            # Fórmula de distancia: d = raiz((x2-x1)^2 + (y2-y1)^2)
            distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            resultado = round(distancia, 2) # Redondeamos para mejor visualización
        except ValueError:
            resultado = "Error en los datos"

    return render_template('index.html', x1=x1, y1=y1, x2=x2, y2=y2, resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)