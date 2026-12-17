---
name: voz-clonada
description: Gera narração com a voz clonada do Pedro, de graça e sem ElevenLabs (Chatterbox Multilingual, licença MIT, roda em CPU). Use quando ele pedir narração na voz dele, documentário narrado ou voz clonada.
---

# /voz-clonada: narração com a voz do Pedro

Português do Brasil, simples. O roteiro passa antes pela skill `/voz`.

## Regras
- **Só a voz do Pedro.** A voz de outra pessoa (inclusive família) só com autorização dela por escrito.
- Vídeo com voz clonada leva o **rótulo de IA** no Instagram (`isAiGenerated`) e, no LinkedIn, um aviso na legenda ("narração com voz sintética").
- **Fora do repositório:** o áudio de referência e as narrações não entram (o repositório é público).
- Os Reels em que ele fala de verdade rendem mais. A voz clonada é para documentário ou narração longa, não para substituir a fala dele.

## Instalar (uma vez por máquina, uns 3 min)
```bash
python3 -m venv vozenv && . vozenv/bin/activate
pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
pip install chatterbox-tts==0.1.7
```
No primeiro uso, o modelo (~2,5 GB) vem do Hugging Face. O script usa `ResembleAI/Chatterbox-Multilingual-pt-br`, a versão de português do Brasil, e só o `ve.pt` do modelo base. O multilíngue padrão sai com sotaque de Portugal (o Pedro reprovou em 17/12).

## Referência da voz
10 a 30 s dele falando limpo. Pode vir de brutos dele (Drive "1 - Brutos"):
```bash
ffmpeg -i bruto.mp4 -vn -ac 1 -ar 24000 -af "highpass=f=90,afftdn=nr=18,loudnorm" ref.wav
```
Em 17/12 funcionou bem com 26 s tirados das falas do Reel "30 dias". O Whisper transcreveu o teste sem erro.

## Gerar
```bash
python -I marketing/ferramentas/voz_clonada.py ref.wav narracao.wav roteiro.txt
```
- `roteiro.txt` tem uma frase por linha.
- Leva cerca de 4 s de processamento para cada 1 s de áudio.
- Depois, confira com `marketing/ferramentas/transcrever.py` e refaça a frase que sair errada.
- **Ajustes de entonação:**
  - `exaggeration` maior deixa mais expressivo;
  - `cfg_weight` menor deixa mais lento e calmo.

## Histórico de testes
- 17/12: o Pedro **reprovou** 4 testes.
  - Referência dos brutos do Reel "30 dias":
    - modelo padrão: saiu com sotaque de Portugal;
    - modelo pt-BR: ainda "estranho".
  - Referência do Reel do sigilo (14 s), 3 ajustes de expressividade: nenhum aprovado.
  - Próximo passo: base gravada de propósito (30 a 60 s, lugar quieto, celular perto da boca, fala natural). Se também não servir, ele mesmo narra ou fica com o ElevenLabs pago.
