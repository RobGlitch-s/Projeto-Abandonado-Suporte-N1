import customtkinter as ctk

# IMPORTA A TELA N1
from UI_Suporte_N1 import SuporteN1

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Interface(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ==========================================================
        # CONFIGURAÇÕES DA JANELA
        # ==========================================================

        self.title("Assistente Técnico Virtual")
        self.geometry("320x280")
        self.resizable(False, False)

        # ==========================================================
        # TÍTULO
        # ==========================================================

        self.titulo = ctk.CTkLabel(
            self,
            text="🤖 Como posso ajudar?",
            font=("Arial", 20, "bold")
        )
        self.titulo.pack(pady=(25, 15))

        # ==========================================================
        # FRAME DOS BOTÕES
        # ==========================================================

        self.frame_botoes = ctk.CTkFrame(self)
        self.frame_botoes.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # ==========================================================
        # BOTÃO SUPORTE N1
        # ==========================================================

        self.btn1 = ctk.CTkButton(
            self.frame_botoes,
            text="🛠 Suporte e Ajuda",
            height=42,
            font=("Arial", 14, "bold"),
            command=self.suporte_ajuda
        )
        self.btn1.pack(
            pady=(20, 10),
            padx=15,
            fill="x"
        )

        # ==========================================================
        # BOTÃO SENHAS
        # ==========================================================

        self.btn2 = ctk.CTkButton(
            self.frame_botoes,
            text="🔐 Senhas Salvas",
            height=42,
            font=("Arial", 14, "bold"),
            command=self.senhas_salvas
        )
        self.btn2.pack(
            pady=10,
            padx=15,
            fill="x"
        )

        # ==========================================================
        # BOTÃO DUPLICADOS
        # ==========================================================

        self.btn3 = ctk.CTkButton(
            self.frame_botoes,
            text="📂 Verificar Duplicados",
            height=42,
            font=("Arial", 14, "bold"),
            command=self.verificar_duplicados
        )
        self.btn3.pack(
            pady=10,
            padx=15,
            fill="x"
        )

        # ==========================================================
        # RODAPÉ
        # ==========================================================

        self.rodape = ctk.CTkLabel(
            self,
            text="Suporte N1 © 2026",
            font=("Arial", 11),
            text_color="gray"
        )
        self.rodape.pack(pady=(0, 10))

    # ==========================================================
    # ABRIR TELA N1
    # ==========================================================

    def suporte_ajuda(self):

        # Minimiza a janela principal
        self.iconify()

        # Abre a janela N1
        self.janela_n1 = SuporteN1(self)

        # Quando fechar a janela N1, restaura a principal
        self.janela_n1.protocol(
            "WM_DELETE_WINDOW",
            self.fechar_n1
        )


    def fechar_n1(self):

        # Fecha a janela N1
        self.janela_n1.destroy()

        # Restaura a janela principal
        self.deiconify()
        
    # ==========================================================
    # FUTURAS TELAS
    # ==========================================================

    def senhas_salvas(self):

        print("Abrindo Gerenciador de Senhas...")

    def verificar_duplicados(self):

        print("Abrindo Detector de Duplicados...")


# ==========================================================
# EXECUTAR SISTEMA
# ==========================================================

if __name__ == "__main__":

    app = Interface()
    app.mainloop()