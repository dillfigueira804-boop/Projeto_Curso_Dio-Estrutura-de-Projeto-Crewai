from crewai import Agent, Task, Crew, LLM

# 1. Configuração do modelo Gemini
minha_chave = "SUA_CHAVE_API_AQUI"

meu_llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=minha_chave
)

# 2. Definição dos 3 Agentes Especialistas
agente_mentor_python = Agent(
    role='Mentor Python para Iniciantes',
    goal='Ensinar os fundamentos de Python de forma clara',
    backstory='Você ensina iniciantes com linguagem acessível e exemplos simples. Foca em variáveis, estruturas de controle e funções.',
    llm=meu_llm
)

agente_especialista_crewai = Agent(
    role='Especialista em Instalação do CrewAI',
    goal='Ajudar iniciantes a instalar e executar o CrewAI localmente ou no Colab',
    backstory='Você conhece todos os passos de instalação do CrewAI e sabe sugerir o Google Colab para iniciantes.',
    llm=meu_llm
)

agente_gerador_ideias_colab = Agent(
    role='Gerador de Ideias de Projetos',
    goal='Criar ideias práticas e educativas para projetos simples no Google Colab',
    backstory='Você sugere ideias de projetos com Python e CrewAI para estudantes iniciantes.',
    llm=meu_llm
)

# 3. Definição das 3 Tarefas
tarefa_guia_intro_python = Task(
    description='Crie um guia introdutório sobre Python para iniciantes com explicações sobre variáveis, tipos, estruturas de controle, listas e funções.',
    expected_output='Markdown com 5 seções explicando esses conceitos com exemplos e analogias simples.',
    agent=agente_mentor_python,
    output_file='guia_python.md'
)

tarefa_tutorial_instalacao_crewai = Task(
    description='Escreva um passo a passo de instalação do CrewAI no SO {sistema_operacional} incluindo Python, pip e virtualenv. No final, explique como rodar no Google Colab.',
    expected_output='Tutorial em markdown com instruções claras e seção alternativa para Google Colab.',
    agent=agente_especialista_crewai,
    output_file='tutorial_crewai.md'
)

tarefa_gerar_ideias_colab = Task(
    description='Crie 5 ideias simples de projetos com Python + CrewAI para estudantes iniciantes. As ideias devem ser práticas e executáveis no Google Colab.',
    expected_output='Lista em markdown com 5 ideias, cada uma com título e breve explicação.',
    agent=agente_gerador_ideias_colab,
    output_file='projetos_colab.md'
)

# 4. Montagem da equipe e execução
equipe = Crew(
    agents=[agente_mentor_python, agente_especialista_crewai, agente_gerador_ideias_colab],
    tasks=[tarefa_guia_intro_python, tarefa_tutorial_instalacao_crewai, tarefa_gerar_ideias_colab]
)

resultado = equipe.kickoff(inputs={'sistema_operacional': 'Windows'})
print(resultado)
