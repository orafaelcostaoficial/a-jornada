# A Jornada — Roadmap

Atualizado em 21/11/2026. É o ponto de partida de cada conversa nova: onde estamos e o que vem a seguir.
As decisões de produto e o desenho das funções ficam no `PLANO.md`. As regras de trabalho e de conteúdo ficam no `CLAUDE.md`.

---

## 1. Onde estamos

| Canal | Versão | Link |
|---|---|---|
| Oficial (família) | **v41** (branch `main`) | https://orafaelcostaoficial.github.io/a-jornada/ |
| Teste | branch `teste`, app separado "Jornada TESTE" | https://orafaelcostaoficial.github.io/a-jornada-teste/ |

### Já está no ar
- **Conteúdo:**
  - **Era 1, Princípio e Patriarcas:** Gênesis e Jó, 35 sessões.
  - **Era 2, Moisés:** Êxodo a Deuteronômio, 32 sessões.
  - **Era 3, Josué e Juízes:** Josué, Juízes e Rute, 11 sessões (v35, **só no teste** até o "pode publicar"). 20 cartas e 11 selos novos, ainda sem imagem; prompts já em `PROMPTS-CARTAS.md` e `PROMPTS-SELOS.md`.
  - Leitura na Nova Bíblia Viva dentro do app (v64; até a v63, Bíblia Livre).
- **Método:** Contexto → Leitura → O que entendi → Aplicação, com o "como foi?" voltando em 3 dias. Revisão em quiz (Leitner). Meta semanal de 5 dias.
- **Personagem:**
  - Pó da terra (nível 0) e fôlego de vida na 1ª sessão.
  - 10 personagens, com fundos em cores vivas por estágio.
  - Painel do XP: quanto falta, de onde veio, últimos ganhos.
- **Mapa (Jornada):**
  - Paisagens em camadas por cenário e caminho ligando as sessões.
  - Mostra só as eras já alcançadas.
  - Ponto atual com o personagem dentro e a etiqueta "Começar".
  - Linha do tempo com datas aproximadas.
- **Álbum:**
  - Cartas de pessoas: 58 cartas, **ainda sem imagem**. Desde a v35 a carta é **conquistada por questionário** (3 perguntas sobre o personagem; banco de 375 perguntas das eras 1 e 2).
  - Selos da Palavra: 24, todos com imagem.
  - Aba Eventos com os selos especiais.
- **Conquistas:**
  - Medalhas de bronze, prata e ouro.
  - Grandes marcos: uma medalha por era, com ícone próprio.
  - Estante com os livros concluídos.
  - Animações ao receber.
- **Desafios sazonais:** ciclo de 5 anos. O **ciclo 1 está todo escrito**, com os 9 selos especiais desenhados.

  | Desafio | Começa em |
  |---|---|
  | Natal | 14/12/2026 |
  | Ano novo | 1/1/2027 |
  | Purim | 16/3/2027 |
  | Páscoa | 21/3/2027 |
  | Mães | 5/5/2027 |
  | Pentecostes | 10/5/2027 |
  | Pais | 4/8/2027 |
  | Crianças | 8/10/2027 |
  | Tabernáculos | 16/10/2027 |

  Cada desafio aparece sozinho na data.
- **Família e nuvem:** perfis no aparelho, "Estudaram junto", família e amigos via Supabase, ranking da semana.
- **Modo escuro:** revisado tela por tela em 20/11/2026.

---

### Viajantes deste celular (v70, 14/12/2026)
- Cada celular usa só os próprios viajantes; os outros da casa aparecem com cadeado. Os pais liberam com o PIN dos pais
  (Perfil → PIN dos pais, no celular de um adulto). "Estudaram junto" mostra só os viajantes do mesmo celular.

## 2. Pendente agora (pequeno)

0. **Trilha infantil (v66 no teste em 13/12/2026; no oficial na v68, 14/12/2026).** O Rafael achou o texto original pesado para as crianças e pediu uma versão realmente infantil, com plano de um ano. Proposta aprovada (Claude Doc "Proposta da trilha infantil"): trilha para 8 a 13 anos que acompanha a adulta com conteúdo próprio; a adulta fica para 14+ e pode ter conteúdo para crianças uma ou duas vezes na semana. Ele disse "Pode começar" para as 15 paradas da era 1, só no app de teste, para o Matheus usar primeiro.
   - **Feito:** `data/infantil-principio.js` (15 paradas: Gn 1–2, 3, 4, 6–9, 11, 12, 18/21, 22, 25, 28, 32–33, 37, 41, 45 e Jó 1/38), cada uma ligada a uma sessão adulta (`sessao`), com ponte, gancho, repare, história recontada em 2 parágrafos, "para os pequenos" (3 frases), trechos escolhidos da NBV (`trechos`), versículo para guardar (conferido letra a letra na NBV), conversa, para fazer e oração. Perfil ganhou **Trilha** (Adulta / Infantil 8 a 13) no Editar viajante; criança nova começa na infantil. Progresso das duas trilhas fica guardado em `sessoes` (ids `k-…`), dá para trocar sem perder nada. Passos da parada: Antes de ler → A história → Na Bíblia → Viver. Meta da semana infantil: 2 dias (+25) e 3 dias (+15). "Estudaram junto" numa sessão adulta conclui a parada correspondente para a criança da trilha infantil. Cartas, selos, marcos e conquistas valem igual (criança acerta 2 de 3 no questionário).
   - **No oficial desde a v68:** o Rafael disse "Pode fazer e publicar no geral" (14/12). `TRILHA_INFANTIL = true` em app.js.
   - **Era 2 (v69, 14/12/2026, teste e oficial):** `data/infantil-moises.js`, 14 paradas: Êx 2 (o bebê no cesto), 2–3 (a sarça), 8–10 (as pragas), 12 (a Páscoa), 14–15 (o mar), 16 (o maná), 19–20 (os Dez Mandamentos), 32 (o bezerro de ouro), Lv 19 (ame o seu próximo), Nm 6 e 9 (a bênção e a nuvem), 13–14 (Josué e Calebe), 21–22 (a serpente de bronze e a jumenta), Dt 6 (Ouça, Israel), 31 e 34 (Moisés vê a terra). Cartas que a criança ganha na era 2: Joquebede, filha do faraó, Moisés, Zípora, Jetro, Arão, faraó do Êxodo, Miriã, Josué, Calebe e Balaão.
   - **Eras 3 e 4 (v71, 15/12/2026, teste e oficial):** o Rafael escolheu "Escrever e publicar". `data/infantil-juizes.js`, 5 paradas: Js 1–4 (forte e corajoso), 2 e 6 (Jericó e Raabe), 24 (eu e a minha casa), Jz 6–7 (Gideão e os 300), Rt 1–4 (Rute). `data/infantil-reino-unido.js`, 19 paradas: 1Sm 3 (Samuel ouve Deus), 16–17 (Davi e Golias), 18 e 20 (Davi e Jônatas), 24 (Davi poupa Saul), 25 (Abigail), 2Sm 6 (Davi dança), 9 (Mefibosete), Sl 1, 19, 23, 91, 121, 139 e 150, 1Rs 3 (Salomão pede sabedoria), 17–18 (Elias), Pv 6:6-11 (a formiga), 30:24-28 (os quatro pequenos), Ec 3:1-8 (tudo tem o seu tempo). Trechos escolhidos para deixar de fora versos pesados (Js 6:21, Jz 7:22, 1Sm 17:46, 1Rs 18:28) e a palavra "prostituta" (Js 2:1, 1Rs 3:16). Pv 30 é de Agur (Pv 30:1), não de Salomão. Cartas da criança: Raabe, Gideão, Noemi, Rute, Boaz, Ana, Eli, Samuel, Davi, Golias, Saul, Jônatas, Abigail, Mefibosete, Salomão, Elias e a viúva de Sarepta. Trilha infantil agora com 53 paradas.
   - **Em aberto:** o banco de perguntas das cartas é o da trilha adulta (pode perguntar algo de trecho que a parada não leu); ranking mistura as duas trilhas; eras 5 em diante ainda sem paradas infantis.
0. **Leitura na Nova Bíblia Viva (v64–v65, publicada no oficial em 13/12/2026).** O Rafael achou a Bíblia Livre arcaica e pediu a troca (NAA não dá: o app é público). Texto da Biblica® Open Nova Bíblia Viva 2007 (CC BY-SA 4.0), da publicação oficial na Digital Bible Library (USX, revisão 15/05/2025), convertido por `ferramentas/onbv_usx_para_json.py` para `data/biblia/onbv/` (66 livros, 31.105 versículos, 116 títulos de salmo na chave "0"). 4.395 referências conferidas (`ferramentas/validar_refs.mjs`), nenhuma faltando; a NBV tem 5 versículos que a Bíblia Livre não tinha (Jz 5:32, 1Sm 20:43, Mc 5:19, Lc 14:5, 3Jo 1:15). Créditos com atribuição, link da licença e aviso da conversão; `data/biblia/onbv/LEIA-ME.md`.
   - **v65 (13/12/2026):** o Rafael escolheu ajustar as perguntas. 52 perguntas de quiz e cartas ajustadas pela redação da NBV: 19 cuja resposta a NBV não trazia (sete tranças, navalha, mil e cem siclos, anel/manto/bordão, talentos, côvados de Golias…), 33 citações na redação antiga ("Aquietai-vos", "Teu povo será meu povo", "Homem esforçado"…); em 4 mudou só a referência (Mefibosete, Abner, Acabe, Diná). Mesma ordem e posição da resposta certa.
   - **Em aberto:** 5 itens do "por trás do texto" falam em côvados onde a NBV já dá metros (arca de Noé Gn 6:15, arca da aliança Êx 25:10, pátio Êx 27:18, Golias 1Sm 17:4, templo 1Rs 6:2).
0. **Era 4, O Reino Unido (v63, escrita em 26/11/2026; publicada no oficial junto com a v65 em 13/12/2026).** 67 sessões no formato novo: 1Sm (9), 2Sm (7), 1Cr (4), Salmos (30; de 5 em 5 até o 115, depois 116–118, o 119 sozinho, 120–127, 128–134, 135–139, 140–144, 145–150), 1Rs (6), Ct (1), Pv (8), Ec (2). 27 cartas com banco de 179 perguntas (respostas em posições variadas: as opções não são embaralhadas no app), 20 selos, 8 marcos, 11 cenas novas no mapa, introdução dos 8 livros. Prompts das cartas e selos gerados (`PROMPTS-CARTAS.md`, `PROMPTS-SELOS.md`), ainda sem imagem. 2.590 referências conferidas contra a Bíblia Livre.
   - **Falta:** conferir no site da SBB os slugs da NAA de 1sm, 2sm, 1cr, sl, 1rs, ct, pv, ec (por enquanto o botão da NAA não aparece nesses livros); subir os prompts novos para `02_Prompts` no Drive.
0. **Novo jeito de escrever as sessões (v62, publicada no oficial em 25/11/2026).** O Rafael achou o tom mecânico (contexto que contava o final, notas que repetiam o versículo, pergunta pulando direto para a vida) e a tela do "como foi?" sem a pergunta. Criada a skill **`jornada-escrita`** (gancho, repare, por trás do texto com selos 📖🔗🔎🗺️ e fonte comprovada, conversa, para fazer com ação de verdade e atitudes bíblicas, tempo com Deus com oração). Regras dele: nada de opinião de estudiosos nem "leitura possível"; fora da Bíblia, só fato com fonte; jejum de criança é sempre de algo, nunca de comida. Gn 1–11 (gn-01 a gn-06) reescritos; passos agora "Antes de ler → Leitura → Entendi → Viver"; o "como foi?" mostra o desafio, a pergunta, a resposta e o passo (registros antigos mostram a pergunta antiga).
   - **Feito (25/11/2026, ainda v62):** o Rafael aprovou ("pode seguir todo nesse novo formato") e as 78 sessões das eras 1 a 3 (Gênesis, Jó, Êxodo a Deuteronômio, Josué, Juízes, Rute) foram reescritas. 915 referências conferidas contra a Bíblia Livre. Itens de fora da Bíblia com fonte: côvado e campo (Britannica, IFAB), Ararate/Urartu, Ur, Harã, tijolo e betume (Britannica), Nilo, Plêiades e Jericó (Britannica; Encyclopaedia Judaica).
   - **Próximo:** novas eras já nascem no formato novo (skill `jornada-escrita`). Avaliar se `CRIANCAS`/`CRIANCAS_FAZER` ainda fazem falta (hoje o texto novo serve à família toda e eles não aparecem nas sessões novas).
1. **Teste separado do oficial (feito, 21/11/2026; v32 no oficial).** O teste virou outro app, em outro endereço: o repositório `a-jornada-teste`, publicado por `ferramentas/publicar_teste.sh`. O conteúdo já foi enviado.
   - **Falta:** (a) ligar o Pages no `a-jornada-teste` (Settings → Pages → Deploy from a branch → `main` / root), o que o Rafael faz pelo celular; (b) com o "pode publicar", levar a v32 da `teste` para a `main`, com o redirecionamento de `/a-jornada/teste/`, o link do rodapé e o cartão "já instalado".
   - **No celular:** desinstalar o teste antigo, se ainda existir, e instalar o novo pelo botão.
2. **Convite × código de amigo (v37, na `teste`, 21/11/2026).** Um familiar colocou o código de amigo no campo do convite e recebeu "convite inválido". Agora: aviso explicando a diferença; texto do "Enviar" diz como usar o código; seção "Este celular está na família errada?" para quem criou família sozinho entrar em outra (os perfis ganham ids novos, `renovarIds` em `store.js`, para não colidir no banco). Sem mudança no Supabase. Publicado no oficial em 21/11/2026 (v37, junto com era 3 e cartas por questionário).
3. **Casa, Família e ranking geral (v38, na `teste`, 22/11/2026).** Casa = quem mora junto (convite); Família = grupo de casas (código da família), uma por casa por enquanto. Aba "Grupos" com Família (ranking semanal) e Geral (mensal, só apelido + personagem; abas XP do mês e Progresso). Apelido no Editar viajante. SQL testado em Postgres 16 (migração das amizades, RLS, anon bloqueado).
   - SQL rodado no Supabase em 22/11/2026 (pelo Chrome do Rafael). Publicado no oficial como v39, junto com os convites por link.
   - **Depois:** casa em mais de uma família (grupos de estudo); moderação de apelidos se o geral abrir para a igreja.
4. **Convites por link (v39, 22/11/2026).** "Enviar convite da casa" e "Enviar" da família mandam mensagem com link `#/entrar/casa/<convite>` ou `#/entrar/familia/<código>`. O app guarda o convite (`ajornada.convite`), tira o código da barra, pede para criar o viajante se for novo e mostra a tela "Entrar na casa/família" (a da família cria a casa junto). Os campos aceitam a mensagem inteira colada. **Atenção iPhone:** app instalado na tela inicial não abre links; aí vale colar a mensagem no campo.
5. **Cartas: uma por sessão, Bíblia no questionário, tela piscando (v40, na `teste`, 22/11/2026).** Piscar: a cada ~2,5 s a sincronização redesenhava o questionário (que por sua vez agendava outra sincronização). Fila de cartas conforme regra do Rafael. Simulação: na era 1 a fila chega a 13 e um personagem pode esperar até 21 sessões; sobram 11 no fim de Rute. Decidido "o da vez + 1 da fila", sem mostrar quem aguarda. Publicado no oficial (v41).
6. **Só apelido + apagar da nuvem (v58–v59, na `teste`, 22/11/2026).** Antes de mandar para famílias da igreja: o viajante tem um campo só, o **apelido** (o nome sumiu do app e do banco). Nome antigo vira apelido quando não havia apelido, e o Hoje mostra "Confira o apelido" até salvar o perfil (`revisarApelido`), porque o apelido aparece no ranking geral. Grupos ganhou a frase do que fica na nuvem e o botão **Apagar meus dados da nuvem** (`apagar_minha_casa()`: apaga casa, perfis, anotações, membros e a casa das famílias; pontos ficam no celular; os outros celulares da casa voltam a funcionar só no aparelho). No banco: `perfis.nome` sempre nulo e gatilho `perfis_sem_nome` tira o nome de `dados` até de app antigo; `ranking_familia()` e `amigos()` devolvem o apelido. SQL testado em Postgres 16 (rodado em cima do schema antigo, duas vezes).
   - **Responsável pela casa (v59, 22/11/2026):** só o celular responsável apaga a casa (`apagar_minha_casa` confere); os outros têm **Tirar este celular da nuvem** (`sair_da_casa`: sai só o celular; se for o último, a casa é apagada). Responsável = quem criou (`familias.responsavel`, gravado no 1º membro); se não estiver mais na casa, o celular mais antigo. Casas antigas: o mais antigo. Mudar de casa zera a antiguidade (`membros.criado_em`). Testado em Postgres 16 e no app com banco simulado.
   - SQL rodado no Supabase em 22/11/2026 (pelo Chrome do Rafael; conferido: nenhum nome no banco, casa com responsável). Publicado no oficial como v59.
7. **v60 (publicada no oficial com a v61, 23/11/2026, sem mudança no banco):**
   - **Carta que não abria:** tentativa com as 3 respostas gravadas mas não fechada (tela de conquistar caía com erro em `q`). `repararCarta` (jogo.js) fecha a tentativa com as respostas dadas, ou descarta sem contar se as perguntas não batem com o banco.
   - **Celebração de nível:** `celebrarNivel` (app.js) com `nivelVisto` no perfil (mescla pelo maior). Vale para qualquer XP (sessão, carta, revisão, aplicação, sincronização), fora de quiz/leitura e sem outra janela aberta. Perfil sem o campo só marca o nível atual (sem celebração retroativa).
   - **Conquistas no Perfil:** Ritmo, Coleção e Prática vêm antes das eras e da estante (as primeiras medalhas ficavam escondidas lá embaixo).
   - **Ranking geral:** selo "você" só no viajante ativo (antes saía em todos da casa).
8. **v61 (publicada no oficial em 23/11/2026, junto com a v60):** Álbum sem "buracos": cartas que você tem e as a conquistar ficam juntas, na ordem da história; as que ainda não apareceram (inclusive as da fila escondida) vão para o bloco "Ainda por descobrir", no fim.
7. ~~Conferir os slugs da NAA~~: feito em 21/11/2026 (`ex`, `lv`, `nm`, `dt` conferidos no site; o botão NAA da era 2 passou a aparecer na v33).

---

## 3. Próximas frentes (em ordem)

| # | Frente | O que é | Esforço |
|---|---|---|---|
| 1 | **Imagens das cartas** | Estilo A aprovado (pintura de livro ilustrado, vertical 3:4, raridade aparece na cena) e moldura nova v42 (placas, joias, cantos). Prompts em `PROMPTS-CARTAS.md`, por lotes (Lote 1 = 12 primeiras do Álbum). O Rafael manda a imagem → Claude confere, converte para JPG q95, salva em `01_Imagens/Cartas` no Drive e instala em `img/cartas/<id>.webp` (600×800) + `COM_IMAGEM`. Lote 1 completo (12 primeiras do Álbum, Adão a Abraão) em 22/11/2026. | Médio, aos poucos |
| 2 | **Objetos ilustrados do mapa** | Trocar os desenhos simples ao lado do caminho (tenda, poço, palmeira…) por ilustrações do Gemini, cerca de 30 nas eras 1 e 2. | Médio |
| 3 | **Fase 1 do PLANO** | Trava de leitura (fim do texto + tempo mínimo), quadros Constância e XP da semana, teto de 3 sessões por dia no ranking, regra da graça. Ver PLANO §2–4. | Médio, só app |
| 4 | ~~Era 3: Josué e Juízes~~ | Escrita em 21/11/2026 (`data/era-juizes.js`, 11 sessões), com o banco de perguntas das cartas (`data/quiz-cartas-juizes.js`). Falta: imagens das 20 cartas e 11 selos; publicar no oficial. Próxima era: **O Reino Unido** (67 sessões), já com o banco de perguntas. | — |
| 5 | **Reencontro dos desafios** | No ciclo 2 (2031), mostrar o que a pessoa escreveu no mesmo desafio 5 anos antes. Depende da sincronização na nuvem estar firme. | Médio |

---

## 4. Depois (backlog)

- **Conteúdo:**
  - Eras 3 a 10: cerca de 190 sessões.

    | Era | Sessões (alvo) |
    |---|---|
    | Josué/Juízes | 11 |
    | Reino Unido | 67 |
    | Reino Dividido | 49 |
    | Exílio | 14 |
    | Depois do Exílio | 12 |
    | Jesus | 19 |
    | Igreja | 31 |
    | Fim do Século I | 6 |

  - Ciclos 2 a 5 de cada desafio sazonal.
  - Cenários do mapa (`js/cenario.js`) e ícone da era (`ICONE_ERA` em `js/jogo.js`, desenho em `js/icones.js`) para cada era nova.
- **Fase 2 do PLANO:** grupos (igreja, célula, turma), com líder, convite e meta coletiva.
- **Fase 3 do PLANO:** lembrete diário por push, ligas (Cevada → Trigo → Oliveira → Videira → Cedro), marcos com cerimônia.

---

## 5. Como retomar numa conversa nova

Diga algo como: *"Projeto A Jornada: leia o ROADMAP.md e vamos para a frente X"*.
O Claude clona o repositório `orafaelcostaoficial/a-jornada` (e anexa o `a-jornada-teste` para publicar o teste) e trabalha na branch `teste`. Ele testa com Playwright a 390×844, nos modos claro e escuro. Depois sobe para o teste e só publica no oficial com o "pode publicar".
Os originais das imagens e os prompts ficam no Drive, em **Projetos/A_Jornada**.

Ao terminar uma frente, atualize este arquivo (seções 1 a 3).
