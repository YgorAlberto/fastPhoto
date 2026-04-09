# 📸 Fast Photo Transfer (Raspberry Pi Edition)

Uma aplicação web ultrarrápida desenvolvida em Flask para compartilhamento local de fotos e vídeos. Ideal para eventos, festas ou locais sem acesso à internet, transformando seu Raspberry Pi em um servidor de arquivos centralizado via Wi-Fi.

## ✨ Funcionalidades

* **Upload em Massa:** Suporte para múltiplos arquivos simultâneos.
* **Capacidade de 5GB:** Configurado para aceitar arquivos e uploads pesados.
* **Download Individual:** Botão para baixar arquivos selecionados um por um diretamente no navegador.
* **Gerenciamento de Pastas:** Crie pastas separadas para diferentes ocasiões.
* **Visualização Híbrida:** Alternância entre modo **Grade (Grid)** e **Lista**.
* **Totalmente Local:** Funciona sem internet (após a primeira configuração).

## 🛠️ Requisitos de Instalação (Primeira Execução)

**⚠️ IMPORTANTE:** Para a primeira configuração, o dispositivo **PRECISA** estar conectado à internet para baixar o Flask e criar o ambiente virtual.

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/YgorAlberto/fastPhoto.git](https://github.com/YgorAlberto/fastPhoto.git)
   cd fast-photo-transfer
   chmod +x start.sh
   ./start.sh
