# 🎯 Stratify 2.0 — Copiloto de Metas & Indicadores com IA (Text-to-Schema)

![Arquitetura](https://img.shields.io/badge/Arquitetura-LLM%20%2B%20Human--in--the--Loop-28a745?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Case%20Study%20Refatorado-1b263b?style=for-the-badge)

## 📖 A História por Trás Deste Projeto (v1.0 ➔ v2.0)

Há mais de dois anos, participei de um processo seletivo para uma plataforma de gestão de desempenho (Mereo) cujo desafio técnico pedia uma **solução baseada em LLMs** para otimizar o cadastro de metas e indicadores.

* **O que eu entreguei na v1.0 (2024):** Como Engenheira de Produção focada em processos, diagnostiquei a fragmentação das telas do sistema e construí um *wizard* navegável em 5 etapas (Grandezas ➔ Unidades ➔ Faixas de Faróis ➔ Indicadores ➔ Carga de Dados) com HTML/CSS/JS puro. Foi uma boa entrega de UX e fluxo determinístico, **mas falhou no requisito central do desafio: não havia Inteligência Artificial Generativa na arquitetura.**
* **O que eu enxerguei hoje (v2.0 — Pós-graduação em Ciência de Dados):** Ao revisitar o problema com maturidade em Engenharia de Dados e IA Aplicada, percebi que o gargalo real não era apenas o número de cliques, mas a **barreira técnica de tradução**: gestores de área sabem o objetivo de negócio em linguagem natural, mas não sabem configurar polaridades, grandezas e faixas de farol.

Este repositório documenta a **refatoração arquitetural completa** do projeto, transformando um formulário manual em um **Copiloto de Performance com LLMs, Structured Outputs e Guarda-corpos (Guardrails)**.

---

## 🏗️ Arquitetura da Solução (v2.0)

Em vez de deixar a IA "livre" para inventar dados, o **Stratify 2.0** separa a interpretação semântica da persistência determinística:

```mermaid
flowchart LR
    A[Gestor: Objetivo em Texto Livre] --> B{Camada LLM / Analisador}
    B -->|Sem métrica ou prazo| C[⚠️ Trava SMART: Bloqueia e Orienta]
    B -->|Objetivo válido| D[Structured Outputs: JSON Tipado]
    D --> E[Auto-preenchimento do Wizard 5 Etapas]
    E --> F[👤 Human-in-the-Loop: Revisão & Carga]
```

### Pilares Técnicos Implementados:
1. **Text-to-Schema com Structured Outputs:** Traduz frases de negócio diretamente para o esquema relacional do sistema (`Pilar Estratégico`, `Rótulo`, `Grandeza`, `Unidade de Medida`, `Polaridade`, `Frequência` e `Faixas de Farol`).
2. **Guarda-corpo Metodológico (Validação SMART):** Impede alucinações bloqueando objetivos genéricos (ex.: *"Melhorar resultados comerciais"*) antes que sujem a base de indicadores, exigindo métrica mensurável e horizonte temporal.
3. **Human-in-the-Loop (Governança):** A IA faz o trabalho pesado de configuração técnica, mas abre o *wizard* pré-preenchido para validação humana antes da publicação no Painel de Performance.
4. **Modo Dual (Zero-Config Demo + API Gemini):** Funciona offline com motor semântico local para demonstração imediata ou conectado via `fetch` à API do Google Gemini (`responseMimeType: "application/json"`).

---

## 📸 Demonstração em Execução

### 1. Fluxo Aprovado: Linguagem Natural ➔ Schema Estruturado
Ao inserir *"Reduzir a taxa de turnover voluntário da operação industrial para no máximo 2% ao mês"*, o copiloto valida os critérios SMART, infere a polaridade negativa e popula automaticamente as tabelas de configuração:

![Fluxo Aprovado](./docs/Stratify-V1.jpeg)

### 2. Guarda-corpo Anti-Alucinação (Trava SMART)
Ao tentar cadastrar uma meta vaga (*"Melhorar os resultados da equipe comercial"*), o sistema barra a geração automática e instrui o usuário sobre os parâmetros ausentes:

![Trava SMART](./docs/Stratify-V2.jpeg)

---

## 🚀 Como Executar Localmente

Não requer instalação de dependências ou backend complexo:
1. Clone este repositório:
   ```bash
   git clone https://github.com/engdalevedove/Stratify-AI-Performance-Copilot.git

2. Abra o arquivo `stratify_v2_ia.html` diretamente em qualquer navegador moderno.
3. *(Opcional)* Cole uma chave de API do Google AI Studio (`AIza...`) no campo indicado para testar a inferência em tempo real com o modelo `gemini-2.5-flash`.

---

## 👩‍💻 Autora
**Tatiani Cristina Dalevedove** — Engenheira de Produção & Cientista de Dados  
[LinkedIn](https://www.linkedin.com/in/tatiani-dalevedove/) | [GitHub](https://github.com/engdalevedove)