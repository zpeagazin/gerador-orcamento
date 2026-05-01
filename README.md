# 📄 Gerador de Orçamentos PDF

> Gere orçamentos com design premium em segundos — feito para freelancers que levam a sério a apresentação do seu trabalho.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![ReportLab](https://img.shields.io/badge/ReportLab-4.x-E63946?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-22C55E?style=flat-square)
![Status](https://img.shields.io/badge/status-ativo-22C55E?style=flat-square)

---

## ✨ Sobre o projeto

Ferramenta em Python que gera PDFs de orçamento com design profissional — layout escuro, tags coloridas por categoria, card de total em destaque e rodapé personalizado.

Ideal para freelancers de design, desenvolvimento web e automação que querem impressionar clientes desde o primeiro contato.

---

## 🎨 Funcionalidades

- Header escuro com nome, título e contatos do freelancer
- Número do orçamento em destaque
- Card do cliente com todas as informações
- Tabela de serviços com categorias coloridas por tag
- Cálculo automático de subtotal, desconto e total
- Bloco de observações com destaque dourado
- Rodapé com data de geração e número do orçamento
- PDF salvo automaticamente na pasta `orcamentos/`

---

## 🚀 Como usar

### 1. Clone o repositório
```bash
git clone https://github.com/zpeagazin/gerador-orcamento.git
cd gerador-orcamento
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure seus dados
Abra o arquivo `gerar_orcamento.py` e edite a seção `FREELANCER`:

```python
FREELANCER = {
    "nome":     "Seu Nome",
    "titulo":   "Sua especialidade",
    "email":    "seu@email.com",
    "telefone": "(00) 9 0000-0000",
    "site":     "github.com/seuusuario",
    "cidade":   "Sua Cidade, UF",
}
```

### 4. Gere o orçamento
```bash
python gerar_orcamento.py
```

O PDF será salvo em `orcamentos/orcamento_001.pdf`.

---

## ⚙️ Personalizando um orçamento

```python
from gerar_orcamento import gerar_orcamento

cliente = {
    "nome":        "João Souza",
    "email":       "joao@empresa.com",
    "empresa":     "Empresa XYZ",
    "telefone":    "(11) 9 9999-8888",
    "cidade":      "São Paulo, SP",
    "observacoes": "Pagamento via PIX. Prazo: 10 dias úteis após aprovação.",
}

servicos = [
    {
        "categoria":      "Design",
        "descricao":      "Criação de logotipo + manual de marca",
        "quantidade":     1,
        "valor_unitario": 500.00,
    },
    {
        "categoria":      "Web",
        "descricao":      "Desenvolvimento de landing page responsiva",
        "quantidade":     1,
        "valor_unitario": 900.00,
    },
]

gerar_orcamento(
    cliente,
    servicos,
    numero="002",
    validade_dias=15,
    desconto=10,
    forma_pagamento="PIX",
)
```

---

## 📁 Estrutura do projeto

```
gerador-orcamento/
├── gerar_orcamento.py   # Script principal
├── requirements.txt     # Dependências
├── orcamentos/          # PDFs gerados (criado automaticamente)
└── README.md
```

---

## 🛠️ Tecnologias

| Biblioteca | Uso |
|---|---|
| `reportlab` | Geração e layout do PDF via canvas |
| `datetime` | Datas automáticas e validade |
| `os` | Criação automática de pastas |

---

## 📌 Roadmap

- [ ] Interface web com Flask para preencher os dados pelo navegador
- [ ] Adicionar logo do freelancer no header
- [ ] Envio do PDF por e-mail direto do script
- [ ] Suporte a múltiplas páginas para orçamentos longos
- [ ] Exportar resumo em Excel também

---

## 🤝 Contribuições

Pull requests são bem-vindos! Abra uma issue com sua sugestão antes de começar.

---

Feito com 🖤 por [Bart](https://github.com/zpeagazin) · Designer & Desenvolvedor Python
