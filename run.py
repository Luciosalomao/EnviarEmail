from app import create_app
from app.config import config
import os

env = os.getenv('FLASK_ENV', 'development')
app = create_app()

if __name__ == '__main__':
    host = os.getenv('FLASK_HOST', 'localhost')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = config[env].DEBUG

    print(f"Servidor rodando em http://{host}:{port}")
    app.run(host=host, port=port, debug=debug)