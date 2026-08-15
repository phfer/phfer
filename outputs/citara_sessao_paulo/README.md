# Sessão editorial — Paulo Henrique / Cítara Marketing

Kit de produção para 20 fotografias institucionais com preservação de identidade. As sete fotos enviadas na conversa são as referências prioritárias; elas devem ser copiadas para `assets/paulo/` antes da execução. O repositório recebido não continha a logo oficial da Cítara, portanto o fluxo **não inventa nem redesenha** a marca.

## Estado desta entrega

- `prompts.json`: prompts completos e individualizados.
- `manifest.json`: enquadramento, roupa, cenário, lente, formato e elemento de marca.
- `avaliacao.json`: grade de avaliação deliberadamente pendente até existirem imagens reais.
- `jobs.jsonl`: plano executável para a CLI oficial de geração de imagens.
- `bases_sem_logo/`: destino das bases geradas.
- `finais_com_logo/`: destino das imagens aprovadas depois da composição da logo oficial.
- `verticais/`, `horizontais/` e `quadradas/`: destinos de publicação.

Nenhuma imagem foi falsamente marcada como final ou aprovada: a ferramenta visual integrada não estava disponível e `OPENAI_API_KEY` não estava configurada no ambiente.

## Formatos

O lote usa exatamente 8 verticais 4:5 (01, 02, 05, 06, 09, 10, 14, 15), 8 horizontais 16:9 (03, 04, 07, 11, 16, 17, 19, 20) e 4 quadradas 1:1 (08, 12, 13, 18). As cenas 06 e 09 foram recompostas verticalmente para resolver a incompatibilidade entre a lista original de nomes (dez verticais e dez horizontais) e a distribuição final solicitada (8/8/4). Cada composição quadrada foi planejada, não recortada automaticamente.

## Como gerar as bases

1. Copie as sete referências para `assets/paulo/` sem incluí-las em commits públicos sem autorização.
2. Exporte `OPENAI_API_KEY` somente no shell.
3. Execute:

   ```bash
   ./scripts/generate_session.sh
   ```

O script usa a CLI oficial instalada em `$CODEX_HOME/skills/.system/imagegen/scripts/image_gen.py`, modelo padrão `gpt-image-2`, qualidade alta e uma chamada distinta por cena. Não há chave em código, prompt, log ou arquivo de saída.

## Marca e validação

Antes de publicar, forneça a logo oficial (preferencialmente SVG ou PNG transparente). Componha-a sobre as superfícies reservadas nas bases, respeitando perspectiva, curvatura, iluminação, reflexo, sombra, textura, opacidade e desfoque. Nunca aceite texto ou símbolo produzido pelo modelo.

Avalie cada final de 0 a 10 nas dez categorias de `avaliacao.json`. Rejeite automaticamente semelhança abaixo de 8, logo abaixo de 9, mãos abaixo de 8, realismo abaixo de 8, anatomia incorreta, texto inválido, hardware deformado ou identidade alterada. A contact sheet só deve ser criada depois de 20 finais aprovados; isso evita apresentar rascunhos como entregáveis.
