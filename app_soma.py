# Importa a biblioteca Gradio e dá a ela o apelido (alias) "gr"
import gradio as gr


# Função que soma dois números
def somar(num1, num2): 
    return num1 + num2

# Criação da interface Gradio
iface = gr.Interface(
    fn = somar,                        # 'fn' é a função que será usada — aqui é a nossa função somar()
    inputs = ["number", "number"],     # Define os tipos de entrada (dois campos numéricos)
    outputs = "number",                # Define o tipo de saída (um número, resultado da soma)
    title = "Calculadora de Somar",    # Título que aparece na parte superior da interface
    description = "Insira dois números para obter a soma",  # Texto explicativo abaixo do título
    theme = "default"                  # Define o tema visual (poderia ser 'huggingface', 'soft', etc.)
)
# Executa a interface no navegador
iface.launch()