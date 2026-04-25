from flask import Blueprint, request, render_template, current_app
from app.email_service import enviar_email_transacional

email_bp = Blueprint('email', __name__)


@email_bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')

    destinatario_email = request.form.get('email')
    destinatario_nome = request.form.get('nome')
    assunto = request.form.get('assunto')
    mensagem = request.form.get('mensagem')

    if not destinatario_email:
        return render_template('index.html', sucesso=False, mensagem='E-mail do destinatario e obrigatorio')

    if not assunto:
        return render_template('index.html', sucesso=False, mensagem='Assunto e obrigatorio')

    if not mensagem:
        return render_template('index.html', sucesso=False, mensagem='Mensagem e obrigatoria')

    api_key = current_app.config.get('BREVO_API_KEY')
    sender_name = current_app.config.get('SENDER_NAME', 'Meu Site')
    sender_email = current_app.config.get('SENDER_EMAIL')

    if not api_key:
        return render_template('index.html', sucesso=False, mensagem='Chave API do Brevo nao configurada')

    if not sender_email:
        return render_template('index.html', sucesso=False, mensagem='E-mail do remetente nao configurado')

    conteudo_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background-color: #007bff;
                color: white;
                padding: 20px;
                text-align: center;
                border-radius: 5px 5px 0 0;
            }}
            .content {{
                background-color: #f9f9f9;
                padding: 30px;
                border-radius: 0 0 5px 5px;
            }}
            .footer {{
                text-align: center;
                margin-top: 20px;
                font-size: 12px;
                color: #666;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>{sender_name}</h2>
            </div>
            <div class="content">
                <h2>Ola, {destinatario_nome}!</h2>
                <p>{mensagem}</p>
                <p>Atenciosamente,<br>{sender_name}</p>
            </div>
            <div class="footer">
                <p>Este e um e-mail automatico. Por favor, nao responda.</p>
            </div>
        </div>
    </body>
    </html>
    """

    sucesso, mensagem_retorno, message_id = enviar_email_transacional(
        destinatario_email=destinatario_email,
        destinatario_nome=destinatario_nome,
        assunto=assunto,
        conteudo_html=conteudo_html,
        api_key=api_key,
        sender_name=sender_name,
        sender_email=sender_email
    )

    return render_template('index.html', sucesso=sucesso, mensagem=mensagem_retorno)