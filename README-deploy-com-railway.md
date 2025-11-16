# Deploy rápido no Railway (passo-a-passo)

### Objetivo
Este projeto é uma aplicação Flask simples (demo) onde ~30 alunos podem acessar e investir um valor subtraído de um capital fixo. O repositório foi preparado para deploy no Railway (plano gratuito).

---

## Arquivos adicionados/alterados
- `main.py` — arquivo principal (Flask) pronto para produção com lock de concorrência.
- `Procfile` — comando para o gunicorn: `web: gunicorn main:app --bind 0.0.0.0:$PORT --workers 1 --threads 4`
- `requirements.txt` — gunicorn fixado.
- Este README com instruções.

---

## Passo-a-passo (rápido) — supondo que você tem git instalado e uma conta no GitHub

1. Vá até a pasta do projeto local:
```bash
cd investorformproject
# certifique-se de que main.py e Procfile estão neste diretório
```

2. Inicialize (ou atualize) o repositório git local:
```bash
git init
git add .
git commit -m "Prepare app for Railway: add main.py, Procfile, pin gunicorn"
```
> Se já existir um repositório remoto (GitHub), pule `git init` e apenas adicione/commit/push.

3. Crie um repositório público no GitHub (por exemplo `investorformproject`) e conecte:
```bash
git remote add origin https://github.com/<seu-usuario>/<seu-repo>.git
git branch -M main
git push -u origin main
```

4. No Railway:
- Faça login em https://railway.app
- Clique em **New Project** → **Deploy from GitHub** (autorize se necessário).
- Escolha o repositório que você acabou de criar/pushar.

5. Configurações no Railway
- Railway detecta automaticamente Python + `requirements.txt`.
- Verifique as variáveis de ambiente (nenhuma obrigatória para essa app).
- Build: Railway executará `pip install -r requirements.txt`.
- Start / Run: Railway geralmente detecta `Procfile`. Se pedir comando de start, use:
```
gunicorn main:app --bind 0.0.0.0:$PORT --workers 1 --threads 4
```

6. Depois do deploy:
- Torne o serviço público (por padrão Railway fornece um domínio público).
- Clique no link do projeto → **Open in browser**. Você terá uma URL pública `https://<nome-do-projeto>.up.railway.app`.

7. Teste
- Abra a URL pública no browser e teste o formulário.
- Para múltiplos alunos simultâneos, basta compartilhar a URL.

---

## Observações importantes
- **Estado em memória**: os investidores são guardados em memória (dicionário Python). Se o Railway escalar para múltiplos processos ou reiniciar, os dados serão perdidos. Para uma apresentação de 1 dia com ~30 usuários simultâneos, isso normalmente funciona; para produção real, use um banco de dados (SQLite/Postgres).
- **Portas e Procfile**: Railway expõe a app pelo `$PORT`. O Procfile com gunicorn garante compatibilidade.
- **Privacidade e CORS**: se for acessado apenas via navegador da mesma origem, não é necessário CORS. Se precisar acessar de outra origem, adicione `flask-cors`.

Boa apresentação — se quiser, eu já posso criar um repositório pronto (ou gerar o ZIP para você subir).
