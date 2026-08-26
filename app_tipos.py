import gradio as gr  # Importa a biblioteca Gradio, usada para criar interfaces gráficas simples para funções Python

# Define uma função que processa diferentes tipos de entrada do usuário
def processar_dados(texto, numero, imagem, lista_texto, cor, opcoes):
    texto_revertido = texto[::-1]  # Inverte o texto digitado pelo usuário (ex: "Python" -> "nohtyP")
    dobro_numero = numero * 2  # Calcula o dobro do número informado
    mensagem_imagem = "Imagem recebida!" if imagem else "Não há imagem recebida"  # Verifica se uma imagem foi enviada

    # Se o campo de lista_texto tiver algo, divide em linhas e cria uma lista de listas (para exibir em tabela)
    lista_processada = [[item] for item in lista_texto.splitlines()] if lista_texto else []
    
    # Retorna todos os resultados processados, que aparecerão na interface
    return(
        texto_revertido,         # Retorna o texto invertido
        dobro_numero,            # Retorna o dobro do número
        mensagem_imagem,         # Retorna mensagem indicando se há imagem
        lista_processada,        # Retorna lista processada em formato de tabela
        f"Cor selecionada: {cor}",  # Retorna a cor escolhida
        opcoes                   # Retorna as opções marcadas pelo usuário
    )

# Cria a interface gráfica com Gradio
iface = gr.Interface(
    fn=processar_dados,  # Define qual função será chamada quando o usuário interagir
    inputs=[  # Define os componentes de entrada da interface (o que o usuário fornece)
        gr.Textbox(label="Texto", placeholder="Digite um texto aqui..."),  # Campo de texto
        gr.Slider(minimum=0, maximum=100, label="Número", value=0),        # Controle deslizante (slider) numérico
        gr.Image(type="pil", label="Imagem"),                              # Campo para enviar imagem
        gr.Textbox(label="Lista de Itens", lines=4, placeholder="Item1\nItem2"),  # Caixa de texto com várias linhas
        gr.ColorPicker(label="Selecione uma cor"),                         # Seletor de cor
        gr.CheckboxGroup(                                                  # Grupo de caixas de seleção
            choices=["Opção 1", "Opção 2", "Opção 3"],
            label="Escolha suas opções"
        )
    ],
    outputs=[  # Define como os resultados da função serão exibidos
        gr.Textbox(label="Texto revertido"),          # Exibe o texto invertido
        gr.Number(label="Dobro do número"),           # Exibe o dobro do número
        gr.Textbox(label="Mensagem sobre a Imagem"),  # Exibe se a imagem foi recebida ou não
        gr.DataFrame(label="Itens da lista", headers=["Itens"]),  # Exibe a lista em formato de tabela
        gr.Textbox(label="Cor selecionada"),          # Exibe a cor escolhida
        gr.Textbox(label="Opções selecionadas")       # Exibe as opções marcadas
    ],
    title="Verificador de Tipos de Entrada e Saída",  # Título da interface
    description="Insira um texto, um número, uma imagem, uma lista de itens, uma cor e opções para ver como a entrada é processada"  # Texto descritivo
)

iface.launch()  # Inicia o servidor local e abre a interface no navegador
