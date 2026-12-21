# Reel "o advogado não gostou" (19/12), no formato da ref 5

Ref 5 = tutorial vertical: gancho em tela cheia com telas girando em 3D em volta da cabeça; depois tela gravada em cima,
rosto num círculo com anel brilhante embaixo, legenda de 1 palavra numa caixinha preta no meio (y 0,57);
texto grande contornado no momento-chave ("ET VOILA" → "ELE TINHA MUITA RAZÃO."); final com "LINK NA BIO" contornado
(branco + dourado), ícones e caixa de comentário sendo digitada.

Fluxo (skill clonar-estilo do pack do Matheus, que NÃO fica no repositório):
1. `python3 prep.py <pasta dos brutos>`: corta a fala (velocidade 1, respiros cortados) → `talk.mkv` + `plano.json`.
   Tempos de palavra: Whisper medium (`<bruto>.m.json`).
2. `montar.py plano_base.json`: cor casada com a ref 5 (trecho 0,3–3,8 s, força 0,75), vinheta e grão.
3. Recorte da pessoa (RVM, `marketing/ferramentas/recortar_pessoa.py`) → `fg/` (gancho) e posição da cabeça para o círculo.
4. `grava.js`: grava o app de verdade (Supabase simulado) com o contrato fictício `contrato-buffet.txt` → pastas A–E.
5. `node render.js q full` → quadros; mixagem voz + efeitos em -14 LUFS; x264 crf 14.
6. `comparar.py` contra a análise da ref.

Brutos, quadros e vídeo final ficam fora do repositório.
