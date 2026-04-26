# Flask + Redis com Docker Compose 🚀

Este projeto foi desenvolvido como material de apoio para a disciplina de **Pensamento Computacional** (Curso de Pedagogia) e como exemplo prático de arquitetura de microsserviços. O objetivo é demonstrar como containers Docker se comunicam em uma rede isolada, utilizando **Redis** para persistência de cache.

![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white)

## 📋 Sobre o Projeto

A aplicação consiste em uma API Flask que contabiliza o número de acessos à página inicial. Em vez de armazenar o contador em memória volátil (que seria zerada a cada restart do app), utilizamos o **Redis** como um banco de dados em cache.

### Conceitos Aplicados:
* **Containerização:** Isolamento do ambiente de execução.
* **Orquestração:** Uso do Docker Compose para gerenciar múltiplos serviços.
* **Service Discovery:** Comunicação entre containers via nome do serviço (`redis`).
* **Variáveis de Ambiente:** Configurações sensíveis via arquivo `.env`.

## 🛠️ Pré-requisitos

* Docker instalado
* Docker Compose instalado

## ⚙️ Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/nome-do-repositorio.git](https://github.com/willer-barros/config-dockercompose-dockerfile.git)
   cd nome-do-repositorio
