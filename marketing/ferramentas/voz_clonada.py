"""Gera narração com a voz clonada do Pedro, em português do Brasil.

Modelo: Chatterbox Multilingual pt-BR (Resemble AI, licença MIT), versão própria para o
português do Brasil. O modelo multilíngue padrão puxa para o sotaque de Portugal.

Uso:  python -I voz_clonada.py REFERENCIA.wav SAIDA.wav roteiro.txt
- REFERENCIA.wav: 10 a 30 s do Pedro falando limpo (só a voz dele).
- roteiro.txt: uma frase por linha; cada linha vira um trecho, juntados com 0,25 s de pausa.
Roda em CPU (cerca de 3,5 s de processamento por segundo de áudio). Toda saída leva a marca
d'água PerTh da Resemble. Vídeo com essa voz: marcar o rótulo de IA no Instagram.
"""
import sys, torch, torchaudio
from pathlib import Path
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from chatterbox.models.t3 import T3
from chatterbox.models.t3.modules.t3_config import T3Config
from chatterbox.models.s3gen import S3Gen
from chatterbox.models.voice_encoder import VoiceEncoder
from chatterbox.models.tokenizers import MTLTokenizer

def baixa(repo, nome):
    return Path(hf_hub_download(repo, nome))

def carrega_ptbr():
    br = "ResembleAI/Chatterbox-Multilingual-pt-br"
    ve = VoiceEncoder()
    ve.load_state_dict(torch.load(baixa("ResembleAI/chatterbox", "ve.pt"), map_location="cpu", weights_only=True))
    t3 = T3(T3Config.multilingual())
    st = load_file(baixa(br, "t3_pt_br.safetensors"))
    t3.load_state_dict(st["model"][0] if "model" in st else st)
    s3 = S3Gen()
    # s3gen_v3 não traz dois buffers do tokenizador; eles são criados no construtor.
    faltou = s3.load_state_dict(torch.load(baixa(br, "s3gen_v3.pt"), map_location="cpu", weights_only=True), strict=False)
    assert set(faltou.missing_keys) <= {"tokenizer._mel_filters", "tokenizer.window"} and not faltou.unexpected_keys, faltou
    tok = MTLTokenizer(str(baixa(br, "grapheme_mtl_merged_expanded_v1.json")))
    return ChatterboxMultilingualTTS(t3.eval(), s3.eval(), ve.eval(), tok, "cpu")

ref, saida, roteiro = sys.argv[1], sys.argv[2], sys.argv[3]
frases = [l.strip() for l in open(roteiro, encoding="utf-8") if l.strip()]
m = carrega_ptbr()
m.prepare_conditionals(ref, exaggeration=0.5)
pausa = torch.zeros(1, int(m.sr * 0.25))
partes = []
for i, f in enumerate(frases, 1):
    print(f"{i}/{len(frases)}: {f}", flush=True)
    partes += [m.generate(f, language_id="pt", cfg_weight=0.5), pausa]
torchaudio.save(saida, torch.cat(partes, dim=1), m.sr)
print("pronto:", saida)
