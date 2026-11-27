# ðŸŽ¯ Stratify 2.0 â€” Copiloto de Metas & Indicadores com IA (Text-to-Schema)

![Badge Python/JS](https://img.shields.io/badge/Arquitetura-LLM%20%2B%20Human--in--the--Loop-28a745?style=for-the-badge)
![Badge Status](https://img.shields.io/badge/Status-Case%20Study%20Refatorado-1b263b?style=for-the-badge)

## ðŸ“– A HistÃ³ria por TrÃ¡s Deste Projeto (v1.0 âž” v2.0)

HÃ¡ mais de dois anos, participei de um processo seletivo para uma plataforma de gestÃ£o de desempenho (Mereo) cujo desafio tÃ©cnico pedia uma **soluÃ§Ã£o baseada em LLMs** para otimizar o cadastro de metas e indicadores.

* **O que eu entreguei na v1.0 (2024):** Como Engenheira de ProduÃ§Ã£o focada em processos, diagnostiquei a fragmentaÃ§Ã£o das telas do sistema e construÃ­ um *wizard* navegÃ¡vel em 5 etapas (Grandezas âž” Unidades âž” Faixas de FarÃ³is âž” Indicadores âž” Carga de Dados) com HTML/CSS/JS puro. Foi uma boa entrega de UX e fluxo determinÃ­stico, **mas falhou no requisito central do desafio: nÃ£o havia InteligÃªncia Artificial Generativa na arquitetura.**
* **O que eu enxerguei hoje (v2.0 â€” PÃ³s-graduaÃ§Ã£o em CiÃªncia de Dados):** Ao revisitar o problema com maturidade em Engenharia de Dados e IA Aplicada, percebi que o gargalo real nÃ£o era apenas o nÃºmero de cliques, mas a **barreira tÃ©cnica de traduÃ§Ã£o**: gestores de Ã¡rea sabem o objetivo de negÃ³cio em linguagem natural, mas nÃ£o sabem configurar polaridades, grandezas e faixas de farol.

Este repositÃ³rio documenta a **refatoraÃ§Ã£o arquitetural completa** do projeto, transformando um formulÃ¡rio manual em um **Copiloto de Performance com LLMs, Structured Outputs e Guarda-corpos (Guardrails)**.

---

## ðŸ—ï¸ Arquitetura da SoluÃ§Ã£o (v2.0)

Em vez de deixar a IA "livre" para inventar dados, o **Stratify 2.0** separa a interpretaÃ§Ã£o semÃ¢ntica da persistÃªncia determinÃ­stica:

```mermaid
flowchart LR
    A[Gestor: Objetivo em Texto Livre] --> B{Camada LLM / Analisador}
    B -->|Sem mÃ©trica ou prazo| C[âš ï¸ Trava SMART: Bloqueia e Orienta]
    B -->|Objetivo vÃ¡lido| D[Structured Outputs: JSON Tipado]
    D --> E[Auto-preenchimento do Wizard 5 Etapas]
    E --> F[ðŸ‘¤ Human-in-the-Loop: RevisÃ£o & Carga]
