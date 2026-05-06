import customtkinter as ctk
import psutil
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SuporteN1(ctk.CTkToplevel):

    def __init__(self, master=None):
        super().__init__(master)

        # ===== CONFIG JANELA =====
        self.title("Suporte N1 - Assistente Técnico")
        self.geometry("750x600")
        self.resizable(False, False)

        # ===== TÍTULO =====
        self.titulo = ctk.CTkLabel(
            self,
            text="🤖 Assistente Técnico N1",
            font=("Arial", 24, "bold")
        )
        self.titulo.pack(pady=(15, 5))

        # ===== SUBTÍTULO =====
        self.subtitulo = ctk.CTkLabel(
            self,
            text="Descreva seu problema ou utilize o diagnóstico rápido",
            font=("Arial", 13)
        )
        self.subtitulo.pack(pady=(0, 15))

        # ===== FRAME PRINCIPAL =====
        self.frame_principal = ctk.CTkFrame(self)
        self.frame_principal.pack(fill="both", expand=True, padx=15, pady=10)

        # ==========================================================
        # ÁREA ESQUERDA
        # ==========================================================

        self.frame_esquerda = ctk.CTkFrame(self.frame_principal)
        self.frame_esquerda.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        # ===== CAMPO DE TEXTO =====
        self.label_problema = ctk.CTkLabel(
            self.frame_esquerda,
            text="Digite seu problema:"
        )
        self.label_problema.pack(anchor="w", padx=10, pady=(10, 5))

        self.textbox_problema = ctk.CTkTextbox(
            self.frame_esquerda,
            height=120
        )
        self.textbox_problema.pack(fill="x", padx=10)

        # ===== BOTÃO DIAGNOSTICAR =====
        self.btn_diagnosticar = ctk.CTkButton(
            self.frame_esquerda,
            text="🔍 Diagnosticar Problema",
            height=40,
            command=self.diagnosticar
        )
        self.btn_diagnosticar.pack(fill="x", padx=10, pady=10)

        # ===== BOTÃO GERENCIADOR =====
        self.btn_taskmanager = ctk.CTkButton(
            self.frame_esquerda,
            text="📊 Abrir Gerenciador de Tarefas",
            height=40,
            fg_color="#2E8B57",
            hover_color="#256f46",
            command=self.abrir_gerenciador
        )
        self.btn_taskmanager.pack(fill="x", padx=10, pady=(0, 15))

        # ===== LABEL DIAGNÓSTICO =====
        self.label_atalhos = ctk.CTkLabel(
            self.frame_esquerda,
            text="Diagnóstico Rápido",
            font=("Arial", 15, "bold")
        )
        self.label_atalhos.pack(anchor="w", padx=10, pady=(10, 5))

        # ===== FRAME BOTÕES =====
        self.frame_botoes = ctk.CTkFrame(self.frame_esquerda)
        self.frame_botoes.pack(fill="x", padx=10, pady=5)

        # ===== BOTÕES =====
        self.btn_wifi = ctk.CTkButton(
            self.frame_botoes,
            text="📶 Wi-Fi",
            width=120,
            command=lambda: self.problema_rapido("wifi")
        )
        self.btn_wifi.grid(row=0, column=0, padx=5, pady=5)

        self.btn_lentidao = ctk.CTkButton(
            self.frame_botoes,
            text="🐢 Lentidão",
            width=120,
            command=lambda: self.problema_rapido("lentidao")
        )
        self.btn_lentidao.grid(row=0, column=1, padx=5, pady=5)

        self.btn_audio = ctk.CTkButton(
            self.frame_botoes,
            text="🔊 Áudio",
            width=120,
            command=lambda: self.problema_rapido("audio")
        )
        self.btn_audio.grid(row=1, column=0, padx=5, pady=5)

        self.btn_apps = ctk.CTkButton(
            self.frame_botoes,
            text="💻 Aplicativos",
            width=120,
            command=lambda: self.problema_rapido("apps")
        )
        self.btn_apps.grid(row=1, column=1, padx=5, pady=5)

        # ==========================================================
        # ÁREA DIREITA
        # ==========================================================

        self.frame_direita = ctk.CTkFrame(self.frame_principal, width=250)
        self.frame_direita.pack(side="right", fill="y", padx=10, pady=10)

        # ===== STATUS =====
        self.label_status = ctk.CTkLabel(
            self.frame_direita,
            text="📊 Status do Sistema",
            font=("Arial", 16, "bold")
        )
        self.label_status.pack(pady=(15, 10))

        self.cpu = ctk.CTkLabel(self.frame_direita, text="CPU: 0%")
        self.cpu.pack(anchor="w", padx=15, pady=5)

        self.ram = ctk.CTkLabel(self.frame_direita, text="RAM: 0%")
        self.ram.pack(anchor="w", padx=15, pady=5)

        self.disco = ctk.CTkLabel(self.frame_direita, text="Disco: 0%")
        self.disco.pack(anchor="w", padx=15, pady=5)

        self.internet = ctk.CTkLabel(
            self.frame_direita,
            text="🌐 Internet: Verificando..."
        )
        self.internet.pack(anchor="w", padx=15, pady=5)

        # ===== SUGESTÕES =====
        self.label_solucoes = ctk.CTkLabel(
            self.frame_direita,
            text="💡 Sugestões",
            font=("Arial", 16, "bold")
        )
        self.label_solucoes.pack(pady=(25, 10))

        self.caixa_solucoes = ctk.CTkTextbox(
            self.frame_direita,
            width=220,
            height=180
        )
        self.caixa_solucoes.pack(padx=10, pady=5)

        self.caixa_solucoes.insert(
            "0.0",
            "• Reinicie o roteador\n"
            "• Limpe arquivos temporários\n"
            "• Feche aplicativos pesados"
        )

        # ===== INICIAR MONITORAMENTO =====
        self.atualizar_status()

    # ==========================================================
    # ATUALIZA STATUS EM TEMPO REAL
    # ==========================================================

    def atualizar_status(self):

        # CPU
        cpu_uso = psutil.cpu_percent()
        self.cpu.configure(text=f"CPU: {cpu_uso}%")

        # RAM
        ram_uso = psutil.virtual_memory().percent
        self.ram.configure(text=f"RAM: {ram_uso}%")

        # DISCO
        disco_uso = psutil.disk_usage('/').percent
        self.disco.configure(text=f"Disco: {disco_uso}%")

        # INTERNET
        try:
            conexao = psutil.net_if_stats()

            conectado = any(
                interface.isup
                for interface in conexao.values()
            )

            if conectado:
                self.internet.configure(
                    text="🌐 Internet: Online"
                )
            else:
                self.internet.configure(
                    text="🔴 Internet: Offline"
                )

        except:
            self.internet.configure(
                text="⚠ Erro ao verificar"
            )

        # Atualiza a cada 2 segundos
        self.after(2000, self.atualizar_status)

    # ==========================================================
    # ABRIR GERENCIADOR
    # ==========================================================

    def abrir_gerenciador(self):

        os.system("taskmgr")

    # ==========================================================
    # DIAGNÓSTICO
    # ==========================================================

    def diagnosticar(self):

        problema = self.textbox_problema.get("0.0", "end").strip()

        self.caixa_solucoes.delete("0.0", "end")

        if problema == "":

            self.caixa_solucoes.insert(
                "0.0",
                "Digite um problema para iniciar o diagnóstico."
            )

        else:

            self.caixa_solucoes.insert(
                "0.0",
                f"Problema identificado:\n\n"
                f"{problema}\n\n"
                f"Soluções sugeridas:\n"
                f"• Reiniciar computador\n"
                f"• Atualizar drivers\n"
                f"• Verificar conexão de rede"
            )

    # ==========================================================
    # PROBLEMAS RÁPIDOS
    # ==========================================================

    def problema_rapido(self, tipo):

        self.caixa_solucoes.delete("0.0", "end")

        if tipo == "wifi":

            texto = (
                "📶 Problema de Wi-Fi\n\n"
                "• Reinicie o roteador\n"
                "• Reinicie o adaptador\n"
                "• Limpe o DNS"
            )

        elif tipo == "lentidao":

            texto = (
                "🐢 Lentidão no sistema\n\n"
                "• Feche programas pesados\n"
                "• Limpe arquivos temporários\n"
                "• Reinicie o computador"
            )

        elif tipo == "audio":

            texto = (
                "🔊 Problema de áudio\n\n"
                "• Verifique volume\n"
                "• Atualize drivers\n"
                "• Reinicie serviço de áudio"
            )

        elif tipo == "apps":

            texto = (
                "💻 Problema em aplicativos\n\n"
                "• Reinstale o aplicativo\n"
                "• Execute como administrador"
            )

        self.caixa_solucoes.insert("0.0", texto)