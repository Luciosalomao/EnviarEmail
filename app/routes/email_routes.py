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

    conteudo_html = render_template('email_template.html',
                                   destinatario_nome=destinatario_nome,
                                   mensagem=mensagem,
                                   sender_name=sender_name)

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