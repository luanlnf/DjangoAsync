# 🌀 Django Async Views

Este projeto foi desenvolvido como um exercício para praticar **views assíncronas** no **Django**, utilizando a biblioteca **httpx** para fazer chamadas HTTP não bloqueantes.

---

## 🚀 Tecnologias Utilizadas
- **Python 3.12+**
- **Django 5+**
- **httpx**
- **asyncio**

---

## ⚙️ Funcionalidades
- Execução assíncrona de tarefas simuladas com `asyncio.sleep()`
- Requisição HTTP externa assíncrona usando `httpx.AsyncClient`
- Retorno de resposta JSON com status HTTP 200

---

## 📁 Estrutura do Projeto

async-views/
│
├── asyncviews/
│ ├── init.py
│ ├── asgi.py
│ ├── settings.py
│ ├── urls.py
│ ├── views.py ← contém a view assíncrona principal
│ └── wsgi.py
│
├── manage.py
└── README.md


---
