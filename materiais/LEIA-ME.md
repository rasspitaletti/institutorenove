# Instituto Renove: materiais e pendências

## Como ver o site
Na pasta do projeto, rode `python -m http.server 8090 --directory site` e abra http://localhost:8090.
Também abre com duplo clique em `site/index.html`, mas o mapa e algumas transições funcionam melhor pelo servidor.

## Originais (não alterados)
- `originais/catalogo-harmonizacao.pdf`: catálogo da clínica. Serviu de referência de identidade e de lista de procedimentos, e dele saíram as imagens do catálogo.
- `originais/drive/`: arquivos baixados da pasta "Projeto Dra.Rose" (logos em PDF, retratos, fotos HEIC, colagens de antes e depois, post 1.png).
- `originais/whatsapp/`: as 3 fotos da clínica enviadas por fora do Drive.
- `pdf-imagens/`: as 99 imagens extraídas do PDF.
- Scripts que geram `site/img/` de novo: `tratar-imagens.py` (retratos e clínica), `antes-depois.py` (pares de antes e depois), `catalogo-imagens.py` (fotos do catálogo).

## De onde vem cada foto do site
| Seção | Origem | Arquivo original |
| --- | --- | --- |
| Abertura (foto grande) | Drive | IMG_9389.jpeg |
| Abertura (foto pequena) e O Instituto | WhatsApp | 3 fotos da clínica |
| Sobre a Dra. | Drive | IMG_9402.jpeg |
| Antes e depois: lábios, nariz, bigode chinês, olheiras, linhas dos olhos | Drive | colagens 0005EB2E, 2101E4D3, DAE8F2D6, D539E44F, F3D00430 |
| Antes e depois: lábios (2º caso) | Drive | IMG_5285.HEIC e IMG_5291.HEIC |
| Antes e depois: harmonização facial | PDF | página 9 do catálogo |
| Catálogo: preenchimento labial | Drive | 1.png (post) |
| Catálogo: os outros 36 procedimentos | PDF | imagens do catálogo |
| Menu e rodapé | Drive | LOGOTIPO Horizontal (PDF) |

Retratos e resultados: só recorte, alinhamento e compressão. Nenhum rosto ou resultado foi retocado.

## Deixados de fora
- Página do catálogo com o Dr. Danilo Madanes, e os serviços ligados a ela (emagrecimento, reposição hormonal, chip da beleza, aplicação de vitaminas).
- Pares de antes e depois que não alinharam bem (perfil em HEIC, papada).
- Arquivos acima de 10 MB no Drive (IMG_9133 a IMG_9616 em alta resolução, todos os vídeos .mp4/.MOV e a pasta "Videos para editar"): o conector do Drive não baixa arquivos desse tamanho.

## Paleta
Dourado #B4996F · dourado escuro #7D6030 · bege #EBE7E0 · fundo #F3F1EE · escuro #1C1712.
Abertura: degradê do off-white #F5F1EA ao dourado-claro #E2CFAE.

## Confirmar antes de publicar
- Autorização por escrito de cada paciente que aparece no antes e depois, e checagem das normas de publicidade do CRBM.
- Direito de uso das imagens do catálogo em PDF: algumas parecem de banco de imagens.
- Endereço e telefone (Estrada de Itapecerica, 6740, CEP 05858-005, (11) 97054-7124): tirados de uma página da Fresha.
- Instagram `@draroselaineferreia`: tirado do post 1.png. Pode ter erro de digitação ("ferreia").
- Link do WhatsApp `https://wa.me/message/WSI2UB7X7IRQA1` (do catálogo): testar em um celular.
- Ano de fundação do Instituto: o site usa 2020, ano em que, segundo a biografia, o salão virou clínica.
- Horário de atendimento.
- Lista de procedimentos: confirmar se todos continuam sendo oferecidos.
- Vídeo da clínica: enviar com menos de 10 MB ou compartilhar de outra forma.
- Domínio e hospedagem.
