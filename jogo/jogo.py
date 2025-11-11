# Função para atualizar a pontuação com base na decisão
def atualizar_pontuacao(pontos, decisao, incidente=False):
    if decisao == "A":
        pontos -= 1  # Penalidade por decisão arriscada
        if incidente:
            pontos -= 2  # Penalidade adicional por incidente grave
    elif decisao == "B":
        pontos += 2  # Pontuação positiva por decisão segura
    else:
        pontos -= 1  # Escolha inválida, perde ponto
    return pontos

# Funções de perguntas baseadas no exercício
def pergunta_1(pontos):
    print("\nPergunta 1: O servidor está exposto à internet.")
    print("A) Publicar o sistema direto na nuvem, sem restrições.")
    print("B) Fazer uma análise de riscos antes da publicação.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Vazamento de dados! Você ignorou riscos.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Boa escolha! Você identificou vulnerabilidades e ganhou um 'escudo de prevenção'.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_2(pontos):
    print("\nPergunta 2: A equipe solicita acesso total aos servidores.")
    print("A) Conceder acesso irrestrito (mais rápido).")
    print("B) Criar política de senhas, perfis e controle de acesso.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Credenciais expostas e contas comprometidas.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Bom trabalho! O controle de acesso reduziu o risco interno.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_3(pontos):
    print("\nPergunta 3: Um cliente exige comprovação de conformidade.")
    print("A) Ignorar normas, ‘já temos antivírus’.")
    print("B) Implementar controles baseados na ISO 27001 e LGPD.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Penalidade por não conformidade e vazamento de dados.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Você reforçou a governança e ganhou um 'selo de conformidade'.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_4(pontos):
    print("\nPergunta 4: Tráfego suspeito vindo do exterior.")
    print("A) Abrir todas as portas para facilitar a comunicação.")
    print("B) Configurar firewall e IDS para análise e bloqueio.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Invasão total — o hacker explorou a porta 22.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Alerta detectado e ataque bloqueado.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_5(pontos):
    print("\nPergunta 5: Um e-mail de 'fatura urgente' chega ao financeiro.")
    print("A) O funcionário abre o anexo.")
    print("B) Treinar a equipe sobre phishing.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Ransomware criptografa o servidor.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("A equipe identifica o golpe e evita o ataque.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_6(pontos):
    print("\nPergunta 6: O site usa formulários sem validação.")
    print("A) Ignorar, ‘ninguém vai invadir’.")
    print("B) Implementar filtros e segurança IP.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Ataque SQL Injection rouba o banco de dados.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Site protegido com WAF e validações.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_7(pontos):
    print("\nPergunta 7: Dados de clientes são armazenados sem criptografia.")
    print("A) Armazenar em texto simples.")
    print("B) Criptografar e usar chaves seguras.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("Dados vazam, multa da LGPD.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Dados seguros, confiança mantida.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

def pergunta_8(pontos):
    print("\nPergunta 8: O IDS detecta anomalias.")
    print("A) Ignorar o alerta.")
    print("B) Acionar o plano de resposta a incidentes.")
    escolha = input("Escolha A ou B: ")
    
    if escolha.lower() == "a":
        print("O ataque escala e paralisa os serviços.")
        pontos = atualizar_pontuacao(pontos, escolha, incidente=True)
    elif escolha.lower() == "b":
        print("Você controla o incidente e restaura o ambiente.")
        pontos = atualizar_pontuacao(pontos, escolha)
    
    print(f"Pontuação atual: {pontos}")
    return pontos

# Função para mostrar o resultado final
def resultado(pontos):
    if pontos >= 12:
        print("\nParabéns! A empresa está protegida.")
    elif pontos >= 8:
        print("\nVocê está em formação. Continue aprimorando suas decisões.")
    else:
        print("\nInfelizmente, a empresa foi comprometida. Estude mais sobre segurança da informação!")

# Função para iniciar o jogo
def iniciar_jogo():
    pontos = 0  # Inicializa a pontuação
    print("Bem-vindo ao Jogo de Decisão - Segurança da Informação!")
    print("Você é um analista de segurança da empresa TechNova e deve tomar decisões para proteger a empresa.")
    
    # Perguntas do jogo
    pontos = pergunta_1(pontos)
    pontos = pergunta_2(pontos)
    pontos = pergunta_3(pontos)
    pontos = pergunta_4(pontos)
    pontos = pergunta_5(pontos)
    pontos = pergunta_6(pontos)
    pontos = pergunta_7(pontos)
    pontos = pergunta_8(pontos)
    
    # Mostra o resultado final
    resultado(pontos)

# Inicia o jogo
iniciar_jogo()
