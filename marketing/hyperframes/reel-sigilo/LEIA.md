# Reel "modo sigilo"

`grava-tela.js`: grava a tela do app (celular 1080x1920) ligando o modo sigilo, com usuário fictício (mock do Supabase). Servir o site em http://localhost:8766 e rodar `node grava-tela.js pasta`.
Vídeos brutos do Pedro ficam no Drive, nunca aqui.

v2 (02/12): pedido do Pedro: sem tratamento de pele/cor, voz natural (-17 LUFS, só highpass e redução leve de ruído), 8% mais lento (setpts/atempo 0.92), zoom só nos cortes reais, efeitos mais baixos. Scripts: trata2.sh, sfx2.py.

Telas do celular: sequências de imagens (media/fl, media/fa) controladas pela linha do tempo; geradas de tela-ligar.mp4 e da rolagem gravada com grava-rola.js (mídia fora do repositório).

v5 (02/12): frases regravadas só em áudio (n1, n2, n3; 6 a 13% mais lentas, volume igualado), cobertas por telas cheias do celular; peças em pecas-v5.json; grava-menu.js grava o menu ⋯ com o cadeado (serve o site direto do disco, sem servidor).
