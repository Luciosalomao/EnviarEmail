import requests
import time

MAX_TENTATIVAS = 3
TEMPO_INICIAL = 1


def enviar_email_com_retry(destinatario_email, destinatario_nome, assunto, conteudo_html, api_key, sender_name,
                           sender_email):

    if not api_key:
        return {"sucesso": False, "erro": "Chave API nao configurada"}

    if not sender_email:
        return {"sucesso": False, "erro": "E-mail do remetente nao configurado"}

    url = "https://api.brevo.com/v3/smtp/email"

    dados_email = {
        "sender": {"name": sender_name, "email": sender_email},
        "to": [{"email": destinatario_email, "name": destinatario_nome}],
        "subject": assunto,
        "htmlContent": conteudo_html
    }

    headers = {
        "accept": "application/json",
        "api-key": api_key,
        "content-type": "application/json"
    }

    tentativa = 0
    ultimo_erro = None

    while tentativa < MAX_TENTATIVAS:
        tentativa += 1

        try:
            response = requests.post(url, headers=headers, json=dados_email, timeout=30)

            if response.status_code == 201:
                message_id = response.json().get('messageId')
                return {
                    "sucesso": True,
                    "mensagem": "E-mail enviado com sucesso",
                    "message_id": message_id,
                    "tentativas": tentativa
                }

            if response.status_code in [429, 500, 502, 503, 504]:
                ultimo_erro = f"Erro {response.status_code}: {response.text}"
                tempo_espera = TEMPO_INICIAL * (2 ** (tentativa - 1))
                print(f"Tentativa {tentativa} falhou. Tentando novamente em {tempo_espera}s...")
                time.sleep(tempo_espera)
                continue

            else:
                return {
                    "sucesso": False,
                    "erro": f"Erro {response.status_code}: {response.text}",
                    "tentativas": tentativa
                }

        except requests.exceptions.Timeout:
            ultimo_erro = "Timeout: Servidor demorou para responder"
            tempo_espera = TEMPO_INICIAL * (2 ** (tentativa - 1))
            print(f"Timeout na tentativa {tentativa}. Re-tentando em {tempo_espera}s...")
            time.sleep(tempo_espera)

        except requests.exceptions.ConnectionError:
            ultimo_erro = "Erro de conexao: Verifique sua internet"
            tempo_espera = TEMPO_INICIAL * (2 ** (tentativa - 1))
            print(f"Erro de conexao na tentativa {tentativa}. Re-tentando em {tempo_espera}s...")
            time.sleep(tempo_espera)

        except Exception as e:
            ultimo_erro = f"Erro inesperado: {str(e)}"
            tempo_espera = TEMPO_INICIAL * (2 ** (tentativa - 1))
            print(f"Erro inesperado na tentativa {tentativa}. Re-tentando em {tempo_espera}s...")
            time.sleep(tempo_espera)

    return {
        "sucesso": False,
        "erro": f"Falha apos {MAX_TENTATIVAS} tentativas. Ultimo erro: {ultimo_erro}",
        "tentativas": MAX_TENTATIVAS
    }


def enviar_email_transacional(destinatario_email, destinatario_nome, assunto, conteudo_html, api_key, sender_name,
                              sender_email):
    resultado = enviar_email_com_retry(
        destinatario_email, destinatario_nome, assunto, conteudo_html,
        api_key, sender_name, sender_email
    )

    if resultado["sucesso"]:
        return True, resultado["mensagem"], resultado.get("message_id")
    else:
        return False, resultado["erro"], None