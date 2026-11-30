
## 26/11/2026 — Posicionamentos (pesquisa para a decisão do titular)
- Meta divulga que, em experimento próprio, conjuntos com posicionamentos Advantage+ tiveram **CPA 11,7% menor** na média do que conjuntos com posicionamento manual. Fonte: página do Meta sobre Advantage+ placements, via ppc.land (25/08/2026). Impacto: alto.
- O Meta passou a **retirar o controle de posicionamentos** de parte das contas desde 25/08/2026; quem perde o controle fica só com regras de valor (value rules) para ajustar lance por posicionamento. Fonte: ppc.land. Impacto: alto — o manual pode deixar de existir na conta.
- Novo recurso: ao excluir posicionamentos, o Meta oferece **"permitir gastos limitados" (até 5% do orçamento)** nos excluídos quando houver chance de bom desempenho. Na nossa conta essa opção está **desmarcada** e não há posicionamento excluído no nível da conta. Fonte: socialmediatoday / mediapost. Impacto: médio.
- Advantage+ placements só liga se **não houver nenhuma exclusão de posicionamento nem de dispositivo**. Fonte: ppc.land. Impacto: médio.
- A conta tem posicionamento novo disponível e **não usado: Feed do Threads**.

### Situação do conjunto "Aberto - MG - Posicionamento Manual" em 26/11/2026
Posicionamentos: **Advantage+ desativado** (manual). Localização: Brasil / Minas Gerais. Público: Advantage+ ligado, idade 22-55 como sugestão. Destino: só WhatsApp (+55 31 9979-2020). Posicionamentos excluídos no nível da conta: nenhum. "Gastos limitados em posicionamentos excluídos": desmarcado. O Meta mostra recomendação ativa para ligar o Advantage+ de posicionamentos e outra de agendamento de anúncios (projeção de +22,8% em conversões ao rodar em horário comercial).

### Números de 16/11 a 25/11 (campanha ficou pausada de 18/11 a 25/11, então são ~3 dias de entrega)
| anúncio | gasto | conversas | custo/conversa |
|---|---|---|---|
| Video 10 | R$ 8,98 | 2 | R$ 4,49 |
| Vídeo 1 | R$ 38,96 | 4 | R$ 9,74 |
| Video 04 | R$ 19,00 | 2 | R$ 9,50 |
| Video 9 | R$ 2,07 | 0 | — (quase não entregou) |
| 8 (desligado em 18/11) | R$ 5,22 | 0 | — |
| Video 5 (desligado) | R$ 27,33 | 0 | — |

Só os 4 ativos: R$ 69,01 / 8 conversas = **R$ 8,63 por conversa** (meta: R$ 13). Com os dois desligados no bolo: R$ 101,56 / 8 = R$ 12,70.

## 30/11/2026 — Conteúdo editado com IA: o que o Meta rotula e o que perde alcance
- O Meta **detecta automaticamente** anúncios criados ou editados com **ferramentas de IA de terceiros** por sinais do padrão da indústria (C2PA/IPTC) e aplica o rótulo "Informações de IA" dentro de "Sobre este anúncio". Fonte: about.fb.com, "Expanding GenAI Transparency for Meta's Ads Products". Impacto: médio.
- Quando a edição significativa vem das **ferramentas de IA generativa do próprio Meta**, o rótulo aparece no menu de três pontos ou ao lado de "Patrocinado"; se o resultado inclui **pessoa fotorrealista gerada por IA**, o rótulo vai para o lado de "Patrocinado". Fonte: a mesma. Impacto: alto — é o que "Conteúdos multimédia flexíveis" e a miniatura "Gerada por IA" ativariam.
- **A punição de alcance é para perfil com PESSOA gerada por IA sem rótulo**: o Instagram passou a exigir o rótulo "perfil gerado por IA" e torna o conteúdo **"não recomendável"** (sem alcance para quem não segue, sem monetização) para quem não rotula. Fonte: MediaPost, "Instagram Limits Reach For Creator Profiles Without 'AI-Generated' Label". Impacto: alto — **não se aplica a nós**: os vídeos são pessoas reais filmadas.
- Ferramentas de edição que mexem em tamanho ou cor podem **embutir sinal de IA no arquivo**, e os sistemas do Meta leem esse sinal para decidir o rótulo. Fonte: Central de Ajuda do Meta, "Como identificar conteúdo de IA nos produtos Meta". Impacto: médio — por isso conferimos os metadados de cada arquivo.

**Situação dos nossos vídeos (Video 9 e Video 10):** conferidos com ffprobe/grep, **sem metadados C2PA nem sinal de IA**; os anúncios estão **sem selo de IA**. A miniatura "Gerada por IA" que o Meta pré-selecionou foi substituída pela capa do titular, e "Conteúdos multimédia flexíveis" está desligado. Conclusão operacional: **a edição assistida (cortes, legendas, zoom, b-roll, capa) não rotula e não perde alcance**; o que rotularia seria rosto/voz sintéticos, fundo gerado, miniatura de IA do Meta ou as melhorias automáticas do Advantage+ criativo — todos desligados por regra do titular.
Rotina a manter: conferir os metadados de cada vídeo antes de entregar e conferir o selo no anúncio depois de publicar.
