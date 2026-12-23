# API de Transcrição e Resposta por Voz (`API_voz.py`)

Fluxo em Python concebido para o **Google Colab** que grava áudio no navegador, transcreve a fala com **Whisper**, envia o texto para a API da **OpenAI** e lê a resposta em voz alta com **gTTS**.

## Estrutura

- `API_voz.py` — script principal com gravação via `google.colab.output`, transcrição, chamada ao modelo e síntese de voz.
- `.gitignore` — ignora áudios temporários, caches e ficheiros de ambiente.

## Requisitos e ambiente

Este script depende de APIs exclusivas do Colab (`google.colab.output`, `google.colab.userdata`, `IPython.display` e caminhos `/content/...`), pelo que não executa diretamente como script local sem adaptação.

Dependências principais:

- `openai` (SDK v1+)
- `openai-whisper`
- `gTTS`

## Configuração da chave

1. No Colab, guarda a chave em **Secrets** com o nome `OPENAI_API_KEY`.
2. Evita deixar chaves fixas ou *fallbacks* literais no código antes de fazer *commit*.
3. Confirma na conta da OpenAI que o projeto associado à chave tem um modelo ativo e saldo disponível na faturação.

## Limitações conhecidas

- A chamada à OpenAI usa a interface do cliente v1+ e exige créditos na organização/projeto; sem saldo, o pedido falha com `429` (`insufficient_quota`).
- Verifica o identificador do modelo antes de correr (evita nomes inexistentes ou descontinuados).

## Referência

Baseado no exemplo original em `https://gist.github.com/korakot/c21c3476c024ad6d56d5f48b0bca92be`.
