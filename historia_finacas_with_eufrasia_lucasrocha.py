import io
import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk 

def mostrar_fato(detalhe):
    messagebox.showinf("Curiosidade Eufrasia", detalhe)
def mostrar_fato(detalhe):
    # messagebox.showinfo("Fato Histórico", detalhe)
    messagebox.showinfo("Curiosidade Eufrasia", detalhe)


janela = tk.Tk()
janela.title("História Financeira: Eufrásia Teixeira Leite")
# janela.geometry("500x580")  # Ajustado o tamanho da tela
janela.geometry("500x580")  # Ajustado o tamanho da tela
janela.configure(bg="#f4f4f9")

lbl_titulo = tk.Label(
    janela,
    text="Eufrásia Teixeira Leite",
    font=("Times New Roman", 26, "bold"),
    bg="#f4f4f9",
    fg="#1b365d",
)
lbl_titulo.pack(pady=7)


lbl_subtitulo = tk.Label(
    janela,
    text="A primeira investidora global do Brasil",
    font=("Arial", 15, "italic"),
    bg="#f4f4f9",
)
lbl_subtitulo.pack(pady=2)


url_imagem = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ9o0SmcXsuv85ixmNYpMEuTSc2T38GdlzKn-eIH2y2men_hW5aEwrNLSo&s=10"


foto_eufrasia = None

try:

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    resposta = requests.get(url_imagem, headers=headers, timeout=5)
    resposta.raise_for_status()  # Confirma que o download deu certo (status 200)

    dados_imagem = resposta.content


    imagem_pil = Image.open(io.BytesIO(dados_imagem))
    imagem_pil = imagem_pil.resize(
        (180, 200), Image.Resampling.LANCZOS
    )  # Redimensiona

    foto_eufrasia = ImageTk.PhotoImage(imagem_pil)


    lbl_imagem = tk.Label(janela, image=foto_eufrasia, bg="#f4f4f9")
    lbl_imagem.image = foto_eufrasia  # Guarda a referência da imagem
    lbl_imagem.pack(pady=10)

except Exception as erro:

    print(f"Erro ao carregar imagem: {erro}")
    lbl_erro = tk.Label(
        janela,
        text="[Foto de Eufrásia Teixeira Leite - Indisponível sem internet]",
        font=("Arial", 9, "italic"),
        fg="gray",
        bg="#f4f4f9",
    )
    lbl_erro.pack(pady=10)


eventos = {
    "1850 - Nascimento": "Nasceu em Vassouras (RJ), no auge do ciclo do café.",
    "1872 - Herança & Europa": "Após perder os pais, mudou-se para Paris e assumiu a gestão da fortuna da família.",
    "1873-1930 - Carteira Global": "Investiu em títulos, ações e ferrovias em 13 países e 7 moedas diferentes.",
    "1930 - Legado": "Faleceu deixando sua fortuna para causas sociais e educacionais no Brasil.",
    "1952 - Herança": "O inventário de Eufrásia Teixeira Leite demorou 22 anos para ser concluído.",
    "1873 - 1887 - Relacionamento": "Eufrásia Teixeira Leite não se casou porque escolheu ter autonomia financeira e liberdade pessoal, fugindo dos padrões do século XIX.",
    # herança, relacionamento.
}


for data, detalhe in eventos.items():
    btn = tk.Button(
        janela,
        text=data,
        font=("Arial", 11),
        bg="#1b365d",
        fg="white",
        relief="flat",
        command=lambda d=detalhe: mostrar_fato(d),
    )
    btn.pack(fill="x", padx=40, pady=6)


janela.mainloop()