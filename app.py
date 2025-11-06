from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import HTTPException, BadRequest, NotFound, MethodNotAllowed, InternalServerError

app = Flask(__name__)

# --- ERRORES HTML ---

@app.errorhandler(BadRequest)
def handle_400(e):
    return render_template('400.html'), 400

@app.errorhandler(NotFound)
def handle_404(e):
    return render_template('404.html'), 404

@app.errorhandler(MethodNotAllowed)
def handle_405(e):
    return render_template('405.html'), 405

@app.errorhandler(InternalServerError)
def handle_500(e):
    return render_template('500.html'), 500


@app.errorhandler(HTTPException)
def handle_api_error(e):
    """Devuelve JSON si el error proviene de una ruta /api/"""
    if request.path.startswith('/api/'):
        response = e.get_response()
        response.data = jsonify(
            code=e.code,
            name=e.name,
            description=e.description
        ).data
        response.content_type = 'application/json'
        return response
    return e 


@app.route('/')
def index():
    return '<h1>Inicio</h1><p>Prueba visitando una ruta inexistente o usando un método no permitido.</p>'


if __name__ == '__main__':
    app.run(debug=True)
