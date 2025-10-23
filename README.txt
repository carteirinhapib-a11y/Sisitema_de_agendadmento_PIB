Sistema de Agendamento PIB
==========================
Como rodar localmente:
  1. python -m venv venv
  2. source venv/bin/activate  (Linux/Mac) ou venv\Scripts\activate (Windows)
  3. pip install -r requirements.txt
  4. python app.py
  5. Acesse http://127.0.0.1:5000

Deploy (ex: Render):
  - Faça upload do repositório.
  - Defina o build command: pip install -r requirements.txt
  - Start command: gunicorn app:app
  - Garanta que arquivos estáticos e visitas.db estejam no repositório.

Observações:
  - visitas.db já foi criado e incluído no pacote.
  - Ajuste permissões/backup do arquivo visitas.db em produção.
