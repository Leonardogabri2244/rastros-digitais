# Missão 07 — Rastros Digitais

## Sobre o projeto

O Rastros Digitais é uma ferramenta educacional desenvolvida em Python para praticar conceitos básicos de OSINT (Open Source Intelligence).

O programa recebe um domínio, realiza uma validação básica de formato e gera um relatório em Markdown.

## Funcionalidades

- Recebimento de domínio pelo terminal.
- Validação básica do formato.
- Registro automático de data e horário.
- Geração de relatório Markdown.
- Registro de fontes públicas de referência.
- Documentação dos limites da investigação.

## Tecnologias utilizadas

- Python 3
- Markdown
- Linux / Kali Linux

## Como executar

```bash
python3 rastros.py
```

Digite o domínio quando solicitado.

O relatório será salvo como `relatorio.md`.

## Limitações

Este projeto não realiza consultas DNS, varreduras de portas, testes de invasão ou coleta automática de informações.

A validação verifica apenas o formato básico do domínio. Ela não confirma sua existência ou propriedade.

## Objetivo educacional

Praticar Python, organização de informações públicas, documentação de fontes e princípios de investigação OSINT responsável.

Projeto desenvolvido para fins educacionais.