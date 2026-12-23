# 🔎 Liga Sudoers — RAG, Busca Vetorial e Produtos de IA

> 🗺️ **Na Jornada, este curso é «O assistente que não acha a resposta».** Você monta a recuperação que acha o trecho certo, com a permissão certa e a versão certa.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_rag) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

![Desafio Engenheiro de Dados](Desafio%20-%20Jornada%20Engenharia%20de%20Dados.png "Desafio Engenheiro de Dados")

> Parte da **Jornada de Dados**. O atendimento da Liga ganhou um assistente — e ele respondeu a um
> cliente com a política de troca do ano passado. Aqui você constrói a **engenharia de dados** por trás
> de um RAG: trazer os documentos, cortá-los, transformá-los em vetores, controlar acesso e frescor, e
> **provar** que a busca acha o documento certo.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa de Docker e `make`.

Você é engenheiro(a) de dados na Liga Sudoers. O assunto é a **recuperação**: achar o trecho certo, com
a permissão certa e a versão certa. Gerar a resposta final (o LLM) é de outra disciplina — por isso o
repositório é leve e **cabe numa máquina de 8 GB**.

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Ingestão** (PDF, HTML, dedup) | "Como trago cada documento para dentro, uma vez só?" |
| **Chunking** | "Onde eu corto o documento, e por quê?" |
| **Embeddings + pgvector** | "Como acho pelo sentido, e não pela palavra exata?" |
| **Permissões** | "Como garanto que o interno não vaza para o cliente?" |
| **Frescor e versão** | "Como faço o vencido sumir sem apagar o histórico?" |
| **Verificação** | "Como sei que a busca está boa — e que não piorou?" |

---

## 🧭 Como a disciplina funciona

```
 documentos (PDF, HTML)
        │  ingestão + dedup (etapa 1)
        ▼
 aluno.documentos ──► cortar em pedaços (etapa 2) ──► aluno.chunks
                                                          │  embeddings (etapa 3)
                                                          ▼
                              busca ◄──────────── aluno.indice (pgvector)
                                │                      ▲        ▲
                   permissão (4) ┘        vigência (5) ┘        │
                                                    verificação (6): recall@k
```

1. **Cada etapa é um notebook guiado**, com um roteiro passo a passo em `trilha/`. A aula vem pronta,
   e cada notebook deixa uma parte para você escrever, na célula que começa com `# SUA VEZ`.
2. **Toda etapa termina com uma prova.** Os dados e o modelo são fixos: a prova refaz a busca na sua
   máquina e exige o mesmo resultado em qualquer máquina.
3. **Um placar mostra o seu avanço**: `make progresso`.
4. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~3 GB de RAM livres e ~6 GB de disco (as imagens trazem o modelo de embeddings)
* [ ] Um navegador

> **Você não precisa instalar Python, Jupyter nem o modelo.** Tudo roda em containers.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** e depois continue do passo
[3. Confira o terreno](#3-confira-o-terreno). **Todos os comandos são digitados no terminal do
Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

| Sistema | Como instalar o `make` |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## ▶️ Começando

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_rag.git
cd jornada_dados_rag
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

### 2. Confira se você tem o `make`

```bash
make --version
```

### 3. Confira o terreno

```bash
make verificar
```

Todas as linhas com ✅. Porta ocupada? O próprio comando diz que linha do `.env` trocar.

### 4. Instale as ferramentas e suba o ambiente

```bash
make instalar
make subir
```

`make instalar` baixa as ferramentas prontas da Jornada (as imagens da família, com o modelo de
embeddings **já embutido**) — só na primeira vez; depois fica guardado no seu computador. `make subir`
liga tudo e carrega os dados da Liga. Ao final, abra o **JupyterLab** no endereço que aparecer
(por padrão **http://localhost:9801**) e comece pela `trilha/01_os_documentos/README.md`.

> Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as ferramentas. Enquanto
> você estiver no meio de um desafio, nada muda. Quando quiser atualizar, feche os desafios abertos
> e rode `make atualizar`.

---

## 🗺️ A trilha

| Etapa | Pasta | Você constrói |
|---|---|---|
| 1 | [`01_os_documentos`](./trilha/01_os_documentos/README.md) | a ingestão de PDF e HTML, sem duplicata |
| 2 | [`02_tres_formas_de_cortar`](./trilha/02_tres_formas_de_cortar/README.md) | três formas de cortar em pedaços |
| 3 | [`03_o_indice_vetorial`](./trilha/03_o_indice_vetorial/README.md) | os embeddings e a busca com pgvector |
| 4 | [`04_permissoes`](./trilha/04_permissoes/README.md) | o filtro de acesso na busca |
| 5 | [`05_frescor`](./trilha/05_frescor/README.md) | a vigência: o vencido some do resultado |
| 6 | [`06_a_verificacao`](./trilha/06_a_verificacao/README.md) | a taxa de acerto e o controle de acesso |

Terminou? Os **[chamados do dia a dia](./desafios/desafios.md)** (`make cenarios`) são problemas reais
para resolver, sem a causa dada.

---

## 🆘 Travou?

| Comando | Para quê |
|---|---|
| `make status` | onde eu parei? containers e placar |
| `make conferir e=3` | a prova de uma etapa |
| `make buscar q="como troco um produto?"` | pergunte ao seu índice |
| `make diagnostico` | junta tudo para o instrutor te ajudar |

Veja também o **[FAQ](./docs/faq.md)**, os **[comandos](./docs/comandos.md)**, o
**[glossário](./docs/glossario.md)** e o **[checklist](./docs/checklist.md)**.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_rag ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_rag` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

---

## 🔁 Atualizar o repositório

Salvou um notebook e o `git pull` reclamou? Guarde a sua cópia e volte o original:

```bash
cp notebooks/03_o_indice_vetorial.ipynb /tmp/meu_notebook.ipynb
git checkout notebooks/03_o_indice_vetorial.ipynb
git pull
```

<!-- videos:inicio apoio -->
## 📚 Material de apoio

Cortes rápidos que ajudam no dia a dia.

**IA generativa e seus usos**

- [Generative AI: Criando o Futuro com Algoritmos #GenerativeAI #ArtificialIntelligence #CreativeTech](https://www.youtube.com/shorts/gIidQBO3baY)
- [IA  Ensinando Máquinas a Compreender Nossas Intenções](https://www.youtube.com/shorts/e98izH1LUXU)
- [IA e Personalização: Experiências Sob Medida  #PersonalizedAI  #ArtificialIntelligence](https://www.youtube.com/shorts/NAjdhxbUc1g)
- [A IA É ESSENCIAL PARA TODAS AS EMPRESAS](https://www.youtube.com/shorts/8GQnKjAV8bM)
- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ)
- [Dados sintéticos são o futuro do teste de IA](https://www.youtube.com/shorts/dyS5cCTjBJE)

**Documentos e dado não estruturado**

- [Dado não estruturado também tem valor](https://www.youtube.com/shorts/xqwtyWzLCPk)
- [Os melhores tipos de dados para armazenar textos e documentos no seu projeto](https://www.youtube.com/shorts/W7It7PTzA2o)

**Versão do dado**

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs)
<!-- videos:fim apoio -->

---

> As senhas do `docker-compose.yml` são de aula, e as portas só abrem na sua máquina (`127.0.0.1`).
> Não publique este ambiente na internet como está.

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**A era da inteligência e dos agentes**

- [Capítulo 08 — A Era da Inteligência: Quando os Sistemas Começaram a Decidir](https://medium.com/@aquino.vale/cap%C3%ADtulo-08-a-era-da-intelig%C3%AAncia-quando-os-sistemas-come%C3%A7aram-a-decidir-2d597759678c) — artigo
- [Capítulo 09 — A Era dos Agentes: Quando a Inteligência Aprendeu a Agir](https://medium.com/@aquino.vale/cap%C3%ADtulo-09-a-era-dos-agentes-quando-a-intelig%C3%AAncia-aprendeu-a-agir-57b36771e457) — artigo

**O que é RAG**

- [RAG: A Revolução da Linguagem que Conecta LLMs ao Conhecimento do Mundo Real](https://medium.com/@aquino.vale/rag-a-revolu%C3%A7%C3%A3o-da-linguagem-que-conecta-llms-ao-conhecimento-do-mundo-real-267acc92c028) — artigo
<!-- videos:fim aprofundar -->
