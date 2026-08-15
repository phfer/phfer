#!/usr/bin/env python3
"""Build the Cítara session metadata and CLI job plan without making API calls."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs/citara_sessao_paulo"

SCENES = [
    (1,"retrato_principal_ceo","4:5","2160x3840","recepção premium","frontal, em pé","85 mm","terno grafite, camisa preta","letreiro na parede","Retrato principal de CEO na recepção, olhar direto, expressão confiante e serena, postura de liderança, profundidade de campo natural e luz editorial suave."),
    (2,"entrada_escritorio","4:5","2160x3840","corredor de entrada","três quartos, caminhando","35 mm","blazer escuro, camiseta preta","porta de vidro","Entrada no escritório carregando pasta executiva e MacBook, equipe discreta ao fundo, movimento natural e rotina de liderança."),
    (3,"caminhando_de_costas","16:9","3840x2160","escritório amplo","costas, plano aberto","24 mm","terno grafite","parede final iluminada","Caminhando de costas rumo à sala principal, estações, monitores e painéis de dados plausíveis, iluminação arquitetônica."),
    (4,"mesa_de_comando","16:9","3840x2160","mesa executiva","sentado, concentrado","35 mm","camisa social preta","caneca e caderneta","CEO na mesa com MacBook Pro, monitores profissionais e Mac mini M4; painéis fictícios de inteligência artificial, cabos e proporções realistas."),
    (5,"perfil_executivo","4:5","2160x3840","parede de vidro","perfil direito","85 mm","camisa azul muito escura","reflexo discreto no vidro","Perfil observando painel estratégico abstrato de campanhas, leads, vendas e automações, luz lateral cinematográfica e expressão analítica."),
    (6,"apresentacao_estrategica","4:5","2160x3840","sala de apresentação","em pé, gesticulando","35 mm","terno preto, sem gravata","placa discreta","Apresentação de estratégia de crescimento em tela grande, gráficos sem texto miúdo, equipe desfocada no primeiro plano."),
    (7,"reuniao_diretoria","16:9","3840x2160","sala de reunião","cabeceira, plano aberto","24 mm","blazer e camiseta premium","cadernetas","Conduzindo conversa estratégica na cabeceira; participantes de costas ou desfocados, notebooks e indicadores fictícios coerentes."),
    (8,"retrato_espontaneo","1:1","2048x2048","reunião informal","meio corpo espontâneo","50 mm","camisa social preta","caneca","Sorriso natural em reunião, inclinado levemente para frente e explicando uma ideia com gesto anatômico natural."),
    (9,"infraestrutura_ia","4:5","2160x3840","sala de infraestrutura","três quartos","35 mm","camisa preta, calça de alfaiataria","placa Cítara I.A.","Ao lado de estação de IA inspirada em DGX, servidores e monitores realistas, tecnologia elegante sem estética de nave espacial."),
    (10,"ecossistema_mac","4:5","2160x3840","estação de trabalho","interação espontânea","50 mm","camiseta institucional preta","mousepad","Organizando Mac mini M4, MacBook Pro, monitor, teclado e tablet com proporções, portas e conexões plausíveis."),
    (11,"central_agentes_ia","16:9","3840x2160","sala de comando","de costas, três quartos","35 mm","blazer escuro","painel Cítara I.A.","Observando painel visual abstrato de agentes conectados a marketing, SEO, atendimento, vendas e análise; robôs físicos discretos e funcionais."),
    (12,"robo_citara","1:1","2048x2048","escritório tecnológico","em pé, interação","50 mm","camiseta institucional","símbolo no robô","Interação natural com pequeno robô assistente premium diante de painel de tarefas; nada infantil ou cartunesco."),
    (13,"detalhe_caderneta","1:1","2048x2048","mesa junto à janela","macro das mãos","100 mm macro","punho de camisa preta","caderneta e caneta","Mãos anatomicamente corretas escrevendo em caderneta premium, relógio elegante, MacBook e parte do rosto desfocados ao fundo."),
    (14,"cafe_decisao","4:5","2160x3840","janela panorâmica","perfil esquerdo, meio corpo","85 mm","blazer e camiseta","xícara","Segurando xícara e observando a cidade ao fim da tarde, expressão reflexiva, luz natural quente e controlada."),
    (15,"biblioteca_empresarial","4:5","2160x3840","biblioteca moderna","lateral espontâneo","35 mm","camisa azul escura","caderneta e lombadas","Escolhendo livro entre capas visuais sem títulos ilegíveis, temas de estratégia, tecnologia e negócios sugeridos apenas pelo design."),
    (16,"podcast_citara","16:9","3840x2160","estúdio de podcast","sentado, três quartos","50 mm","camiseta institucional","letreiro iluminado","Conversando em estúdio premium com microfone profissional, fones na mesa e painéis acústicos sofisticados."),
    (17,"videoconferencia","16:9","3840x2160","sala privativa","por cima do ombro","35 mm","camisa social preta","caneca e caderneta","Videoconferência fictícia com pessoas não reconhecíveis; tela, perspectiva, reflexos e periféricos coerentes."),
    (18,"retrato_autoridade","1:1","2048x2048","estúdio escuro","close frontal","85 mm","terno preto, camisa preta","logo desfocada","Close sério e confiante, pele e barba naturais, iluminação de três pontos nas cores oficiais extraídas da marca."),
    (19,"escritorio_noturno","16:9","3840x2160","escritório noturno","sentado, perfil três quartos","50 mm","camisa azul muito escura","wallpaper discreto","Trabalho noturno concentrado sem exaustão, dashboards fictícios, cidade ao fundo e reflexos realistas no vidro."),
    (20,"visao_de_futuro","16:9","3840x2160","janela panorâmica","costas e leve perfil","24 mm","terno grafite","parede lateral","Fundador observando a cidade ao fim da tarde, composição cinematográfica e postura serena voltada ao futuro."),
]

IDENTITY = "Use todas as sete fotos em assets/paulo como referências obrigatórias da mesma pessoa, Paulo Henrique. Preserve exatamente formato e proporções do rosto, linha do cabelo, olhos castanhos e distância entre eles, nariz, boca, queixo, barba curta escura, tom e textura natural de pele, idade aparente e estrutura corporal. Não criar um homem genérico, não rejuvenescer, não emagrecer o rosto e não embelezar."
LOOK = "Fotografia editorial empresarial extremamente realista em escritório contemporâneo premium de marketing, tecnologia, automação e IA; arquitetura possível de existir, materiais naturais, sombras, perspectiva e reflexos coerentes; pele com poros, roupa de tecido fosco e aparência de câmera profissional."
NEG = "Evitar: identidade diferente, pele plástica, assimetria ocular, mãos deformadas, dedos extras ou unidos, membros duplicados, dentes estranhos, texto aleatório, logo gerada, objetos flutuantes, hardware derretido, cabos impossíveis, perspectiva ou reflexos incoerentes, marcas concorrentes, excesso de neon, ficção científica, 3D, ilustração, cartoon, videogame, watermark."

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for folder in ("bases_sem_logo", "finais_com_logo", "verticais", "horizontais", "quadradas"):
        (OUT / folder).mkdir(exist_ok=True)
    prompts, manifest = {}, []
    for n, slug, ratio, size, setting, angle, lens, outfit, brand, direction in SCENES:
        suffix = {"4:5":"4x5", "16:9":"16x9", "1:1":"1x1"}[ratio]
        filename = f"{n:02d}_{slug}_{suffix}.png"
        prompt = f"Use case: identity-preserve\nAsset type: fotografia institucional Cítara Marketing\nPrimary request: {direction}\nScene/backdrop: {setting}.\nSubject: {IDENTITY}\nStyle/medium: {LOOK}\nComposition/framing: {angle}; enquadramento {ratio}; lente equivalente a {lens}.\nWardrobe: {outfit}.\nBranding: gerar a cena-base sem logotipo e reservar uma superfície fisicamente plausível para composição posterior de {brand}; nenhum texto na imagem-base.\nConstraints: olhos, mãos e equipamentos anatomicamente corretos; exatamente cinco dedos por mão visível; dashboards abstratos sem dados reais.\n{NEG}"
        prompts[f"{n:02d}"] = {"filename": filename, "prompt": prompt}
        manifest.append({"scene": n, "name": slug, "filename": filename, "format": ratio, "size": size, "outfit": outfit, "setting": setting, "angle": angle, "lens": lens, "brand_element": brand, "status": "pending_generation"})
    (OUT / "prompts.json").write_text(json.dumps(prompts, ensure_ascii=False, indent=2) + "\n")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    evaluation = {f"{n:02d}": {"status":"pending_generation", "scores": {k: None for k in ("semelhanca","rosto","maos","ambiente","logo","equipamento","iluminacao","composicao","contexto_empresarial","aparencia_premium")}} for n, *_ in SCENES}
    (OUT / "avaliacao.json").write_text(json.dumps(evaluation, ensure_ascii=False, indent=2) + "\n")
    jobs = [{"prompt": prompts[f"{m['scene']:02d}"]["prompt"], "use_case":"photorealistic-natural", "size":m["size"], "quality":"high", "output_format":"png", "out":m["filename"]} for m in manifest]
    (OUT / "jobs.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False)+"\n" for j in jobs))
    print(f"Prepared {len(SCENES)} scenes in {OUT}")

if __name__ == "__main__":
    main()
