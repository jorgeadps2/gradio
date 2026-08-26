# Importa a biblioteca Gradio e dá o apelido (alias) "gr"
import gradio as gr

# Define uma função chamada "reverter_texto"
def reverter_texto(texto):    # Aqui usamos "fatiamento" (slicing) com [::-1]
    # Isso é um recurso do Python que lê a string de trás para frente - # Exemplo: "Python"[::-1] → "nohtyP"
    texto_revertido = texto[::-1]

    # A função retorna duas coisas:
    return texto_revertido, len(texto_revertido) # função retorna o texto invertido e o numero de caracteres

# print(reverter_texto("Olá Mundo"))
# # Saída esperada: ('odnuM álO', 9)

iface = gr.Interface(
    fn=reverter_texto,
    inputs="text",
    outputs=["text", "number"],
    title="Reverter o Texto",
    description="Insira o Texto para reverte-lo e contar os caracteres"
)

# Executa a interface no navegador
iface.launch()