# Projeto Transformer e Tokenização BPE

Este repositório contém a implementação de um modelo Transformer funcional e um motor de tokenização **Byte Pair Encoding (BPE)**, desenvolvidos durante as aulas de Processamento de Linguagem Natural e Inteligência Artificial.

---

## Estrutura do Projeto

O código está organizado de forma modular para facilitar a manutenção e o teste de cada componente da arquitetura.

### Pasta `src/model`

| Arquivo | Descrição |
|---|---|
| `add_norm.py` | Implementação de Layer Normalization e conexões residuais. |
| `attention.py` | Mecanismo de Scaled Dot-Product Attention utilizando PyTorch. |
| `decoder.py` | Bloco do Decoder com Masked Self-Attention e Cross-Attention. |
| `encoder.py` | Bloco do Encoder para processamento da sequência de entrada. |
| `ffn.py` | Camada Feed-Forward com ativação ReLU. |
| `transformer.py` | Classe principal que integra Encoder, Decoder e camadas de Embedding. |

### Pasta `src/` (Scripts de Suporte)

| Arquivo | Descrição |
|---|---|
| `data_loader.py` | Carregamento do dataset Multi30k do Hugging Face e criação de lotes para treino. |
| `tokenizer_utils.py` | Funções auxiliares para tokenização e aplicação de padding. |
| `bpe_engine.py` | Motor lógico do algoritmo BPE (Tarefas 1 e 2 do Lab 6). |
| `wordpiece_test.py` | Testes de segmentação morfológica com o tokenizador WordPiece do BERT. |
| `train.py` | Loop de treinamento com otimizador Adam e Cross-Entropy Loss. |
| `inference.py` | Script para testes de inferência e validação de overfitting. |

### Raiz

| Arquivo | Descrição |
|---|---|
| `main.py` | Ponto de entrada para execução dos experimentos. |
| `requirements.txt` | Listagem de bibliotecas necessárias (`torch`, `transformers`, `datasets`). |

---

## Relatório de Tokenização (Lab 6)

### Análise de Sub-palavras (WordPiece)

Durante os testes com o tokenizador `bert-base-multilingual-cased`, observou-se a presença de sinais de cerquilha (`##`) em diversos tokens, como em `##er`, `##amente` ou `##mente`.

Estes sinais indicam que o token é uma **sub-unidade de uma palavra maior**. O uso desta técnica impede o travamento do modelo diante de palavras que não constam originalmente em seu vocabulário (**Out-of-Vocabulary**). Ao decompor termos complexos em morfemas menores que o modelo já conhece, a arquitetura consegue processar textos de forma mais flexível e eficiente.

---

## Instruções de Execução

**1. Instale as dependências:**

```bash
pip install -r requirements.txt
```

**2. Execute o projeto:**

```bash
python main.py
```

---

## Citação de Uso de IA Generativa
Utilizei IA generativa (Gemini) para:
- Estruturar a modularização dos arquivos para seguir padrões de Engenharia de Software.
- Auxilio na criação do README.md