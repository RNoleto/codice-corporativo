"""
Backup Seguro de Credenciais e Chaves de Acesso no Google Drive · Códice Corporativo
Salva client_secrets.json, token.json (YouTube) e token_drive.json na pasta protegida na nuvem.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

README_CONTENT = """# 🔐 Credenciais e Chaves de Acesso · Códice Corporativo

Este diretório contém as credenciais seguras e tokens OAuth 2.0 autorizados para a automação e esteira de produção do canal **Códice Corporativo**.

---

## 📁 Arquivos Incluídos:

1. **`client_secrets.json`**
   - **Origem:** Google Cloud Platform Console (Projeto: *Codice Corporativo / Ramon Noleto*).
   - **Tipo:** Aplicação Desktop (Installed App).
   - **Client ID:** `483733076632-15i27q40d34ck13b5v9l9e7k7mknivf5.apps.googleusercontent.com`
   - **Finalidade:** Permite autenticar as APIs do YouTube e Google Drive via OAuth 2.0.

2. **`token.json`**
   - **Serviço:** YouTube Data API v3.
   - **Canal Vinculado:** **Códice Corporativo** (`@codicecorporativo`, ID: `UCh0XXlS1_w84DDPtSw47ctQ`).
   - **Escopos:**
     - `https://www.googleapis.com/auth/youtube.upload`
     - `https://www.googleapis.com/auth/youtube`
     - `https://www.googleapis.com/auth/youtube.force-ssl`
   - **IMPORTANTE:** Este token é exclusivo do YouTube e foi autenticado selecionando diretamente a Conta de Marca (Brand Account) do canal. **NUNCA** adicione escopos do Drive neste token, pois Contas de Marca geram erro `servicerestricted` no Google Drive.

3. **`token_drive.json`**
   - **Serviço:** Google Drive API v3.
   - **Conta Vinculada:** Conta Google principal pessoal (com permissão na pasta raiz compartilhada `1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC`).
   - **Escopos:** `https://www.googleapis.com/auth/drive`.
   - **Finalidade:** Sincronização automatizada de vídeos renderizados, áudios, roteiros em PDF e miniaturas.

---

## 🛠️ Como Restaurar em uma Nova Máquina:
1. Clone o repositório: `git clone https://github.com/RNoleto/Codice-Corporativo.git`
2. Baixe estes 3 arquivos (`client_secrets.json`, `token.json` e `token_drive.json`) desta pasta do Google Drive.
3. Cole os 3 arquivos diretamente na raiz do projeto (`D:\\Documents\\Codice-Corporativo\\` ou na raiz do seu clone).
4. O arquivo `.gitignore` do repositório já está configurado para **proteger e nunca versionar** esses tokens no GitHub.
"""

def backup_credentials():
    print("Desativado: credenciais não são mais copiadas para o Google Drive.")
    print("Cadastre/renove os segredos em tools/import_secrets.py --channel codice-corporativo --apply.")
    return None

if __name__ == "__main__":
    backup_credentials()
