# 🎯 Stratify 2.0 — Copiloto de Metas & Indicadores com IA (Text-to-Schema)

![Badge Python/JS](https://img.shields.io/badge/Arquitetura-LLM%20%2B%20Human--in--the--Loop-28a745?style=for-the-badge)
![Badge Status](https://img.shields.io/badge/Status-Case%20Study%20Refatorado-1b263b?style=for-the-badge)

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