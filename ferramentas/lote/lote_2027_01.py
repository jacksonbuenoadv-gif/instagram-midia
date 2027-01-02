# -*- coding: utf-8 -*-
"""Lote de carrosséis v3 produzidos com antecedência (02 a 15/01/2027). Gera spec.json, legenda.txt e alt.json em posts/<data>/.
Uso: python3 ferramentas/lote/lote_2027_01.py  (depois rode gerar_v3.py em cada pasta)"""
import json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]
WA = "(31) 99979-2020"
PRAZO = "Regra geral: **5 anos** durante o contrato e até **2 anos** depois de sair da empresa, com exceções (CF, art. 7º, XXIX). Consulte logo."
PRAZO_LEG = "⏳ Existe prazo para entrar na Justiça. A regra geral é de 5 anos durante o contrato e até 2 anos depois de sair da empresa (CF, art. 7º, XXIX), com exceções: consulte logo."
FOTOS = {  # arquivo: background-position
    "gravata-olhar-camera": "50% 0%", "escritorio-maos-unidas-notebook": "50% 0%", "gravata-frontal-mesa": "50% 0%",
    "escritorio-mao-no-queixo": "50% 0%", "gravata-mao-no-peito": "50% 0%", "retrato-terno": "50% 0%",
    "gravata-bracos-cruzados": "50% 0%", "escritorio-com-caneta": "50% 0%", "gravata-maos-unidas": "50% 0%",
    "sala-reuniao": "50% 0%", "gravata-mao-na-gravata": "50% 0%", "escritorio-maos-na-cintura": "50% 0%",
    "gravata-recostado": "50% 0%", "bracos-cruzados": "50% 0%",
}

P = []
def post(**k): P.append(k)

post(data="2027-01-02", tipo="D", selo="OUVE UM APITO QUE NÃO PARA?", kicker="DOENÇA OCUPACIONAL",
 titulo="==Zumbido== no ouvido por causa do barulho do trabalho?", quem="Quem trabalha perto de máquina, motor ou fone precisa saber disso.",
 dor="Zumbido ou perda de audição por causa do barulho no trabalho",
 big="PODE", label="ser doença do trabalho.",
 ps=["Se o barulho do serviço **causou ou piorou** a perda de audição, ela pode ser reconhecida como **doença ocupacional**.", "O nome técnico é **PAIR**: perda auditiva induzida por ruído."],
 src="Lei 8.213/91, arts. 20 e 21, I", n=["A resposta está no próximo slide", "Nem todo zumbido conta", "Os sinais que aparecem primeiro", "O que a empresa precisa fazer", "As provas que você não pode perder", "E o prazo?"],
 c_title="Quando o zumbido ==conta==?", c1=("CONTA", "há ligação com o serviço", ["Ruído alto e frequente no posto", "Perda que apareceu ou piorou no trabalho", "Barulho somado a outra causa"]),
 c2=("ATENÇÃO", "precisa ser investigado", ["Perda sem exposição a ruído", "Problema só por idade", "Sem exame não dá para saber"]), tip="O trabalho não precisa ser a única causa.",
 l_title="Sinais que pedem ==exame==", l_intro="Procure um médico se você percebe:",
 l=[("ear", "Apito ou chiado no ouvido", "piora no silêncio ou na hora de dormir."), ("volume-2", "TV e celular sempre alto", "a família reclama antes de você notar."), ("users", "Dificuldade de entender conversa", "principalmente com barulho em volta.")],
 l_src="Procure um otorrino e peça audiometria",
 o_title="O que a ==empresa== deve", o=[("shield", "Proteger", "Controlar o ruído e fornecer protetor auricular adequado (NR-6 e NR-9)."), ("stethoscope", "Examinar", "Fazer audiometrias no admissional, periódico e demissional (NR-7).")],
 o_warn="Protetor entregue não apaga o direito: o que vale é se ele protegeu de verdade.",
 k_title="Provas do seu ==ouvido==", k=[("activity", "Audiometrias", "as antigas e as novas, para comparar"), ("file-text", "PPP e exames da empresa", "peça cópia: mostram o ruído do posto"), ("stethoscope", "Laudo do otorrino", "com a explicação da perda"), ("shield", "Registro de EPI", "se recebeu, quando e qual")],
 lei=("CONCEITO", "Doença do trabalho é a adquirida em função das condições em que o serviço é feito (Lei 8.213/91, art. 20)."), lei2=("ESTABILIDADE", "Afastado pelo INSS por doença do trabalho, há **12 meses** de garantia após o fim do benefício (art. 118)."),
 res=["Barulho no trabalho pode causar **perda de audição** e zumbido.", "Faça **audiometria** e compare com os exames antigos.", "A empresa deve **controlar o ruído** e examinar.", "Guarde **PPP, laudos e exames**. Existe **prazo**."],
 envie="quem trabalha no barulho", cta="Seu ouvido mudou ==no trabalho==?",
 tags=["#perdaauditiva", "#zumbidonoouvido", "#PAIR"])

post(data="2027-01-03", tipo="A", selo="SAÚDE E LIMPEZA, ATENÇÃO", kicker="ACIDENTE DE TRABALHO",
 titulo="==Me furei com agulha== no trabalho. O que fazer?", quem="Enfermagem, laboratório, limpeza e coleta de lixo precisam ver isso.",
 dor="Se furou com agulha ou teve contato com sangue no serviço",
 big="SIM,", label="é acidente.",
 ps=["Acidente com agulha ou material contaminado no serviço é **acidente de trabalho** e deve ser **registrado**.", "Procure atendimento **na mesma hora**: a prevenção de infecções tem prazo curto."],
 src="Lei 8.213/91, arts. 19 e 21, III", n=["O primeiro passo vem agora", "O erro que enfraquece a prova", "Quem corre esse risco", "A empresa tem obrigação", "Guarde estas provas", "E o prazo?"],
 c_title="Fez certo ou ==errado==?", c1=("FAÇA", "nas primeiras horas", ["Lavar com água e sabão", "Ir ao atendimento de urgência", "Avisar a chefia por escrito"]),
 c2=("EVITE", "o que apaga a prova", ["Deixar para depois", "Não registrar porque foi só um furinho", "Sair sem cópia do atendimento"]), tip="Mesmo sem doença, o registro protege você no futuro.",
 l_title="Quem mais se ==expõe==", l_intro="Não é só hospital:",
 l=[("syringe", "Enfermagem e laboratório", "agulhas, lâminas e coletas."), ("trash-2", "Limpeza e coleta de lixo", "material descartado no saco errado."), ("stethoscope", "Dentistas e auxiliares", "instrumentos perfurantes e respingos.")],
 l_src="NR-32: segurança em serviços de saúde",
 o_title="O que a ==empresa== deve", o=[("file-text", "Registrar", "Emitir a CAT até o 1º dia útil seguinte (art. 22)."), ("shield", "Proteger", "Dar EPI, coletor de perfurocortante e treinamento (NR-32).")],
 o_warn="Se a empresa não fizer a CAT, você, o médico ou o sindicato podem registrar.",
 k_title="Provas do ==acidente==", k=[("file-text", "CAT e ficha de atendimento", "com data e hora"), ("activity", "Exames de sangue", "os do dia e os de acompanhamento"), ("message-square", "Aviso à chefia", "mensagem ou e-mail"), ("users", "Nomes de quem viu", "colegas que podem confirmar")],
 lei=("DOENÇA POR CONTAMINAÇÃO", "Equipara-se a acidente a doença que vem de contaminação acidental no exercício da atividade (Lei 8.213/91, art. 21, III)."), lei2=("CAT", "Deve ser comunicada até o 1º dia útil seguinte ao acidente (art. 22)."),
 res=["Furo com agulha no serviço é **acidente de trabalho**.", "Vá ao atendimento **na mesma hora**.", "Exija a **CAT**: você também pode registrar.", "Guarde **exames e ficha**. Existe **prazo**."],
 envie="um colega da saúde ou da limpeza", cta="Se furou ==no serviço==?",
 tags=["#enfermagem", "#acidentebiologico", "#CAT"])

post(data="2027-01-04", tipo="D", selo="SEM SALÁRIO E SEM BENEFÍCIO?", kicker="ALTA DO INSS",
 titulo="O INSS deu ==alta== e a empresa não me deixa voltar", quem="Quem está sem salário e sem benefício precisa saber disso.",
 dor="INSS deu alta, médico da empresa não libera e o salário sumiu",
 big="ISSO", label="é o limbo.",
 ps=["Se você se apresenta e a empresa **impede o retorno**, ela não pode simplesmente deixar você **sem renda**.", "O TST entende que isso é **ilícito** e gera **dano moral presumido**."],
 src="TST, Tema 88 (tese vinculante)", n=["O que o TST decidiu", "O que fazer hoje mesmo", "Os erros que custam caro", "A saída da empresa", "Prove que você quis voltar", "E o prazo?"],
 c_title="Como ==agir== no limbo?", c1=("FAÇA", "para se proteger", ["Apresentar-se à empresa", "Pedir a recusa por escrito", "Guardar o resultado do INSS"]),
 c2=("EVITE", "o que te prejudica", ["Sumir esperando a empresa ligar", "Aceitar recusa só de boca", "Assinar documento sem ler"]), tip="Sem prova de que você tentou voltar, o pedido enfraquece.",
 l_title="Sinais de que você está no ==limbo==", l_intro="Veja se é o seu caso:",
 l=[("ban", "INSS encerrou o benefício", "e você recebeu alta."), ("stethoscope", "Médico da empresa diz inapto", "e não deixa você trabalhar."), ("wallet", "Sem salário nem benefício", "o contrato fica parado e a conta chega.")],
 l_src="Caso típico tratado no Tema 88 do TST",
 o_title="Caminhos da ==empresa==", o=[("user-check", "Receber de volta", "Aceitar o retorno, se preciso em função compatível com a sua limitação."), ("wallet", "Pagar", "Se impede o retorno, assumir a remuneração enquanto a situação não se resolve.")],
 o_warn="A empresa pode contestar a alta do INSS, mas não pode deixar você sem renda.",
 k_title="Prove que você ==quis voltar==", k=[("file-text", "Carta de alta do INSS", "com a data do fim do benefício"), ("send", "Pedido de retorno por escrito", "e-mail, mensagem ou carta protocolada"), ("stethoscope", "ASO e laudos", "o do médico da empresa e o seu"), ("wallet", "Holerites e extratos", "mostram que o salário parou")],
 lei=("TESE DO TST", "Impedir o retorno após a alta e inviabilizar a remuneração é ato ilícito, com dano moral presumido (Tema 88)."), lei2=("PRAZO", PRAZO),
 res=["Alta do INSS + empresa recusa = **limbo**.", "**Apresente-se** e peça a recusa por escrito.", "A empresa não pode deixar você **sem renda**.", "Guarde **alta, mensagens e holerites**."],
 envie="quem está parado sem receber", cta="Preso no ==limbo== do INSS?",
 tags=["#INSS", "#limboprevidenciario", "#altadoinss"])

post(data="2027-01-05", tipo="A", selo="APANHOU OU FOI AGREDIDO NO SERVIÇO?", kicker="ACIDENTE DE TRABALHO",
 titulo="Fui ==agredido== no trabalho. É acidente de trabalho?", quem="Comércio, transporte, saúde e segurança precisam saber disso.",
 dor="Foi agredido por cliente, colega ou terceiro no trabalho",
 big="SIM,", label="pode ser.",
 ps=["Agressão sofrida **no local e no horário de trabalho**, de terceiro ou colega, **equipara-se a acidente de trabalho**.", "Também conta a ofensa física **por disputa ligada ao trabalho**, no local e horário do serviço."],
 src="Lei 8.213/91, art. 21, II", n=["A lei responde agora", "Quando não conta", "Os casos mais comuns", "O que a empresa precisa fazer", "As provas que somem rápido", "E o prazo?"],
 c_title="Quando a agressão ==conta==?", c1=("CONTA", "em regra", ["Cliente ou terceiro no seu posto", "Colega, no horário de trabalho", "Briga por disputa do trabalho"]),
 c2=("DEPENDE", "precisa analisar", ["Briga por motivo só pessoal", "Fora do trabalho, sem ligação", "Quando cada um conta uma versão"]), tip="A CAT deve ser feita mesmo que a empresa discorde.",
 l_title="Acontece ==muito== com", l_intro="Quem lida com o público:",
 l=[("store", "Comércio e atendimento", "cliente exaltado, assalto, empurrão."), ("bus", "Motoristas e cobradores", "passageiro ou briga de trânsito em serviço."), ("heart-pulse", "Saúde e escolas", "paciente, acompanhante ou aluno.")],
 l_src="Lesão física e trauma psicológico podem contar",
 o_title="O que a ==empresa== deve", o=[("file-text", "Registrar", "Emitir a CAT até o 1º dia útil seguinte (art. 22)."), ("shield", "Prevenir", "Adotar medidas de segurança para o risco conhecido do posto.")],
 o_warn="Indenização da empresa depende do caso: risco da atividade, falha na segurança e provas.",
 k_title="Provas que ==somem rápido==", k=[("video", "Imagens das câmeras", "peça logo, costumam ser apagadas"), ("file-text", "Boletim de ocorrência", "e exame de corpo de delito"), ("stethoscope", "Atendimento médico", "e laudo psicológico, se houver trauma"), ("users", "Testemunhas", "nome e contato de quem viu")],
 lei=("EQUIPARAÇÃO", "Agressão, sabotagem ou terrorismo de terceiro ou colega, no local e horário de trabalho (art. 21, II, a), e ofensa física por disputa do trabalho (art. 21, II, b)."), lei2=("PRAZO", PRAZO),
 res=["Agressão no serviço pode ser **acidente de trabalho**.", "Faça **CAT, BO** e atendimento médico.", "Peça as **imagens** antes que sumam.", "Trauma também conta. Existe **prazo**."],
 envie="quem atende o público", cta="Agredido ==trabalhando==?",
 tags=["#violencianotrabalho", "#CAT", "#direitodotrabalhador"])

post(data="2027-01-06", tipo="A", selo="AFASTADO? CONFIRA SEU FGTS", kicker="FGTS NO AFASTAMENTO",
 titulo="A empresa ==parou o FGTS== enquanto estou afastado?", quem="Quem está afastado por acidente ou doença do trabalho precisa conferir.",
 dor="Afastado por acidente ou doença do trabalho e o FGTS parou de cair",
 big="NÃO", label="pode parar.",
 ps=["Na **licença por acidente de trabalho**, a empresa é **obrigada** a continuar depositando o FGTS.", "Vale também para a **doença do trabalho**, que a lei equipara a acidente."],
 src="Lei 8.036/90, art. 15, § 5º", n=["Confira no seu extrato", "A diferença que muda tudo", "Como conferir em 3 passos", "O que a empresa deve fazer", "Guarde isto", "E o prazo?"],
 c_title="Tem direito ao ==depósito==?", c1=("SIM", "a empresa deposita", ["Acidente (B91)", "Doença do trabalho", "Primeiros 15 dias"]),
 c2=("EM REGRA, NÃO", "atenção ao tipo", ["Auxílio comum (B31)", "Doença comum", "Aposentadoria por invalidez"]), tip="Era do trabalho e veio B31? Pode corrigir.",
 l_title="Confira em ==3 passos==", l_intro="Leva poucos minutos:",
 l=[("smartphone", "Abra o app FGTS", "veja o extrato da conta da empresa."), ("calendar", "Compare os meses", "desde a data do afastamento."), ("file-search", "Veja o tipo do benefício", "B91 é acidentário, B31 é comum.")],
 l_src="O app FGTS é gratuito, da Caixa",
 o_title="O que a ==empresa== deve", o=[("wallet", "Depositar", "Manter os depósitos durante o afastamento acidentário."), ("file-text", "Comunicar", "Emitir a CAT, que ajuda o INSS a reconhecer o nexo.")],
 o_warn="Depósito que faltou pode ser cobrado, com reflexo na multa de 40% em caso de dispensa sem justa causa.",
 k_title="Guarde ==isto==", k=[("file-text", "Carta do INSS", "mostra se é B91 ou B31"), ("wallet", "Extrato do FGTS", "salve em PDF, mês a mês"), ("clipboard-check", "CAT", "prova que foi do trabalho"), ("stethoscope", "Atestados e laudos", "com data e motivo")],
 lei=("LEI DO FGTS", "O depósito é obrigatório na licença por acidente do trabalho (Lei 8.036/90, art. 15, § 5º)."), lei2=("PRAZO", PRAZO),
 res=["Afastamento **acidentário** mantém o **FGTS**.", "Confira o **extrato** no app.", "Se veio **B31** mas era do trabalho, peça revisão.", "Depósito faltando pode ser **cobrado**."],
 envie="um colega afastado", cta="Seu FGTS ==sumiu== no afastamento?",
 tags=["#FGTS", "#B91", "#afastamento"])

post(data="2027-01-07", tipo="D", selo="CORTARAM SEU PLANO DE SAÚDE?", kicker="PLANO DE SAÚDE",
 titulo="Afastado e a empresa ==cortou o plano de saúde==?", quem="Quem está em tratamento pelo acidente ou doença precisa saber disso.",
 dor="A empresa cortou seu plano de saúde durante o afastamento",
 big="NÃO", label="pode cortar.",
 ps=["Com o contrato suspenso por **auxílio acidentário** ou **aposentadoria por invalidez**, o plano oferecido pela empresa **deve ser mantido**.", "É o momento em que você mais precisa dele."],
 src="TST, Súmula 440, reafirmada no Tema 220", n=["O que diz o TST", "Quando vale a regra", "O que fazer agora", "O que a empresa deve", "Guarde estas provas", "E o prazo?"],
 c_title="A regra ==vale== para você?", c1=("VALE", "Súmula 440", ["Auxílio-doença acidentário (B91)", "Aposentadoria por invalidez", "Plano que a empresa já oferecia"]),
 c2=("ANALISAR", "não pare aqui", ["Auxílio comum (B31)", "Doença do trabalho não reconhecida", "Regra própria em acordo coletivo"]), tip="Mesmo no B31, há decisões mantendo o plano. Vale analisar.",
 l_title="Cortaram? Faça ==isto==", l_intro="Sem perder tempo:",
 l=[("message-square", "Peça o motivo por escrito", "e a data do cancelamento."), ("file-text", "Junte o tratamento", "consultas, remédios e exames marcados."), ("scale", "Busque orientação rápida", "a Justiça pode mandar religar em caráter urgente.")],
 l_src="A urgência depende das provas",
 o_title="O que a ==empresa== deve", o=[("heart-pulse", "Manter", "O plano nas condições que já eram oferecidas."), ("receipt", "Cobrar igual", "A sua parte continua sendo sua: combine como pagar.")],
 o_warn="Deixar de pagar a sua cota pode ser usado para cancelar: guarde os comprovantes.",
 k_title="Provas do ==corte==", k=[("smartphone", "Carteirinha e app do plano", "print do status cancelado"), ("message-square", "Comunicação da empresa", "e-mail, carta ou mensagem"), ("file-text", "Carta do INSS", "mostra o tipo de benefício"), ("receipt", "Despesas pagas do bolso", "notas e recibos")],
 lei=("SÚMULA 440 DO TST", "Assegura a manutenção do plano de saúde no contrato suspenso por auxílio-doença acidentário ou aposentadoria por invalidez."), lei2=("PRAZO", PRAZO),
 res=["No **afastamento acidentário**, o plano **continua**.", "Peça o **motivo do corte** por escrito.", "Guarde **despesas e mensagens**.", "Dá para pedir **religação urgente** na Justiça."],
 envie="quem está em tratamento", cta="Ficou ==sem plano== no tratamento?",
 tags=["#planodesaude", "#B91", "#direitodotrabalhador"])

post(data="2027-01-08", tipo="D", selo="CÂNCER, HIV OU DOENÇA GRAVE", kicker="DEMISSÃO DISCRIMINATÓRIA",
 titulo="Fui ==demitido com doença grave==. Isso pode?", quem="Quem foi mandado embora no meio do tratamento precisa ler.",
 dor="Foi demitido depois que a empresa soube da sua doença grave",
 big="PODE", label="ser discriminação.",
 ps=["Doença grave que gera **estigma ou preconceito** traz a **presunção** de que a demissão foi discriminatória.", "Nesse caso, a empresa precisa **provar outro motivo**."],
 src="TST, Súmula 443; Lei 9.029/95", n=["O que o TST presume", "Nem toda doença entra", "Seus caminhos", "O que a empresa precisa provar", "Guarde estas provas", "E o prazo?"],
 c_title="Vale a ==presunção==?", c1=("PODE VALER", "conforme o caso", ["HIV", "Câncer", "Outra doença grave com estigma"]),
 c2=("SEM PRESUNÇÃO", "ainda dá para provar", ["Doença sem estigma reconhecido", "Empresa não sabia da doença", "Motivo real e comprovado"]), tip="Mesmo sem presunção, a discriminação pode ser provada.",
 l_title="O que você pode ==pedir==", l_intro="Quando a discriminação é reconhecida:",
 l=[("undo-2", "Voltar ao emprego", "reintegração com salários do período."), ("wallet", "Ou receber em dobro", "o período afastado, se preferir não voltar."), ("scale", "Dano moral", "conforme o caso e as provas.")],
 l_src="Lei 9.029/95, art. 4º",
 o_title="O que a ==empresa== precisa", o=[("file-search", "Provar o motivo", "Mostrar razão real, sem ligação com a doença."), ("calendar", "Explicar a data", "Por que justo depois de saber do diagnóstico.")],
 o_warn="Cada caso é analisado pelas provas. Não há resultado automático.",
 k_title="Provas da ==ligação==", k=[("stethoscope", "Diagnóstico e laudos", "com datas"), ("message-square", "Avisos à empresa", "atestados entregues, mensagens"), ("calendar", "Linha do tempo", "diagnóstico, aviso e demissão"), ("users", "Testemunhas", "comentários de chefia ou colegas")],
 lei=("SÚMULA 443 DO TST", "Presume-se discriminatória a dispensa de empregado com HIV ou outra doença grave que suscite estigma ou preconceito."), lei2=("PRAZO", PRAZO),
 res=["Doença grave com estigma gera **presunção**.", "Dá para pedir **retorno** ou **pagamento em dobro**.", "Monte a **linha do tempo** com datas.", "Há **prazo**: não espere."],
 envie="quem está em tratamento", cta="Demitido ==no tratamento==?",
 tags=["#demissaodiscriminatoria", "#cancer", "#reintegracao"])

post(data="2027-01-09", tipo="A", selo="USA SEU CARRO OU MOTO NO SERVIÇO?", kicker="ACIDENTE DE TRABALHO",
 titulo="Bati com ==meu próprio carro== a serviço. E agora?", quem="Vendedor, técnico externo e entregador com vínculo precisam ver.",
 dor="Bateu o próprio carro ou moto fazendo serviço para a empresa",
 big="SIM,", label="é acidente.",
 ps=["Cumprindo **ordem** ou em **viagem a serviço**, o acidente conta como de trabalho, mesmo **fora do horário e do local**.", "Vale **com veículo próprio** também."],
 src="Lei 8.213/91, art. 21, IV", n=["O que a lei diz", "Quando não conta", "Quem passa por isso", "E o prejuízo do veículo?", "Provas da ordem de serviço", "E o prazo?"],
 c_title="Conta como ==a serviço==?", c1=("CONTA", "em regra", ["Visita a cliente ou entrega", "Buscar peça a pedido da chefia", "Viagem a trabalho"]),
 c2=("DEPENDE", "precisa analisar", ["Desvio grande por assunto pessoal", "Passeio fora do roteiro", "Sem prova da ordem"]), tip="O segredo está em provar que você estava a serviço.",
 l_title="Acontece com ==quem==", l_intro="Trabalho na rua:",
 l=[("briefcase", "Vendedores e representantes", "rotas de visita a clientes."), ("wrench", "Técnicos externos", "instalação e manutenção."), ("bike", "Motoboys com carteira", "entregas e serviços de rua.")],
 l_src="Autônomo e aplicativo têm análise própria",
 o_title="O que a ==empresa== deve", o=[("file-text", "Registrar", "Emitir a CAT até o 1º dia útil seguinte (art. 22)."), ("wallet", "Responder", "Danos podem ser cobrados conforme a culpa ou o risco da atividade.")],
 o_warn="Indenização não é automática: depende do caso, da atividade e das provas.",
 k_title="Prove que era ==serviço==", k=[("message-square", "Mensagem com a ordem", "WhatsApp, e-mail ou aplicativo"), ("map-pin", "Localização e rota", "histórico do GPS e da agenda"), ("file-text", "BO e ficha médica", "com hora e local"), ("receipt", "Orçamentos e notas", "do conserto e do tratamento")],
 lei=("FORA DO LOCAL", "Acidente na execução de ordem ou em viagem a serviço, inclusive com veículo do próprio segurado (art. 21, IV, a e c)."), lei2=("PRAZO", PRAZO),
 res=["Acidente **a serviço** é acidente de trabalho.", "Vale com **veículo próprio**.", "Guarde a **ordem**, a rota e o **BO**.", "Exija a **CAT**. Existe **prazo**."],
 envie="quem trabalha na rua", cta="Bateu ==a serviço==?",
 tags=["#acidentedetransito", "#motoboy", "#CAT"])

post(data="2027-01-10", tipo="D", selo="VOLTOU E NÃO AGUENTA A MESMA FUNÇÃO?", kicker="RETORNO DO INSS",
 titulo="Voltei do INSS e ==não consigo fazer a mesma função==", quem="Quem ficou com limitação depois do acidente ou doença precisa saber.",
 dor="Voltou ao trabalho com limitação e mandaram fazer a mesma coisa",
 big="VOCÊ", label="pode mudar de função.",
 ps=["Com limitação, o trabalho precisa ser **compatível** com a sua capacidade, e há a **reabilitação profissional** do INSS.", "Forçar a mesma tarefa pode **piorar a lesão**."],
 src="Lei 8.213/91, arts. 89 a 93", n=["O que a lei garante", "Fique atento", "Seus direitos no retorno", "O que a empresa e o INSS fazem", "Guarde estas provas", "E o prazo?"],
 c_title="No retorno, ==pode==?", c1=("DEVE", "respeitar a limitação", ["Seguir o ASO e o laudo médico", "Adaptar posto ou função", "Encaminhar para reavaliação"]),
 c2=("NÃO DEVE", "sinais de alerta", ["Ignorar restrição médica", "Obrigar a carregar o proibido", "Isolar ou humilhar quem voltou"]), tip="Peça o exame de retorno antes de assumir a tarefa.",
 l_title="Direitos que ==acompanham== o retorno", l_intro="Podem valer juntos:",
 l=[("shield-check", "Estabilidade de 12 meses", "após auxílio acidentário (art. 118)."), ("coins", "Auxílio-acidente", "se a sequela reduzir a capacidade (art. 86)."), ("graduation-cap", "Reabilitação profissional", "preparo para outra atividade (art. 89).")],
 l_src="Lei 8.213/91",
 o_title="Quem ==faz o quê==", o=[("stethoscope", "Empresa", "Fazer o exame de retorno e respeitar as restrições (NR-7)."), ("graduation-cap", "INSS", "Oferecer reabilitação quando a pessoa não pode voltar à função.")],
 o_warn="Não abandone o trabalho sem orientação: documente a restrição e a recusa.",
 k_title="Provas da ==limitação==", k=[("file-text", "Laudo com restrições", "o que não pode fazer e por quanto tempo"), ("clipboard-check", "ASO de retorno", "peça cópia"), ("message-square", "Pedidos por escrito", "de mudança de função"), ("camera", "Rotina do posto", "peso, postura e movimentos")],
 lei=("REABILITAÇÃO", "A habilitação e a reabilitação profissional são devidas aos segurados incapacitados para o trabalho (art. 89)."), lei2=("ESTABILIDADE", "Quem recebeu auxílio acidentário tem garantia de **12 meses** após o fim do benefício (art. 118)."),
 res=["Limitação pede **função compatível**.", "Faça o **exame de retorno** e leve laudos.", "Pode haver **estabilidade** e **auxílio-acidente**.", "Registre tudo **por escrito**."],
 envie="quem voltou com sequela", cta="Voltou e ==não aguenta==?",
 tags=["#reabilitacao", "#auxilioacidente", "#retornoaotrabalho"])

post(data="2027-01-11", tipo="A", selo="QUEBROU UM OSSO NO SERVIÇO?", kicker="ACIDENTE DE TRABALHO",
 titulo="==Quebrei um osso== no trabalho. Quem paga meu salário?", quem="Quem vai ficar engessado e parado precisa saber.",
 dor="Fraturou no trabalho e não sabe quem paga o salário",
 big="15", label="dias a empresa paga.",
 ps=["Nos primeiros **15 dias** o salário é da **empresa**. A partir do **16º**, o **INSS** paga o benefício.", "Sendo acidente, o código certo é **B91** (acidentário)."],
 src="Lei 8.213/91, arts. 59 e 60, § 3º", n=["Quem paga depois do 15º dia", "O código que muda tudo", "O que você ganha com o B91", "O que a empresa precisa fazer", "Guarde estas provas", "E o prazo?"],
 c_title="==B91== ou B31?", c1=("B91", "acidentário", ["Mantém depósito do FGTS", "Garante 12 meses após a alta", "Reconhece a ligação com o trabalho"]),
 c2=("B31", "comum", ["Em regra, sem FGTS", "Em regra, sem estabilidade", "Pode ser revisto se foi do trabalho"]), tip="Confira o código na carta do INSS.",
 l_title="Além do ==salário==", l_intro="Conforme o caso, pode haver:",
 l=[("coins", "Auxílio-acidente", "se sobrar sequela que reduza a capacidade."), ("receipt", "Despesas e lucros cessantes", "quando a empresa tem responsabilidade."), ("scale", "Danos morais e estéticos", "conforme as provas.")],
 l_src="Lei 8.213/91, art. 86; Código Civil, arts. 949 e 950",
 o_title="O que a ==empresa== deve", o=[("file-text", "Emitir a CAT", "Até o 1º dia útil seguinte ao acidente (art. 22)."), ("wallet", "Pagar os 15 dias", "Salário integral no começo do afastamento.")],
 o_warn="Sem CAT da empresa, você, o médico ou o sindicato podem registrar.",
 k_title="Provas da ==fratura==", k=[("activity", "Raio-X e laudos", "do dia e do acompanhamento"), ("file-text", "CAT", "com a descrição do acidente"), ("camera", "Foto do local", "piso, escada ou máquina"), ("users", "Testemunhas", "quem viu ou socorreu")],
 lei=("QUEM PAGA", "A empresa paga os primeiros 15 dias; o benefício do INSS começa no 16º (art. 59 e art. 60, § 3º)."), lei2=("PRAZO", PRAZO),
 res=["Até 15 dias: **empresa**. Depois: **INSS**.", "Acidente pede benefício **B91**.", "B91 mantém **FGTS** e dá **12 meses** de garantia.", "Exija a **CAT** e guarde os exames."],
 envie="quem está de gesso", cta="Quebrou um osso ==no serviço==?",
 tags=["#fratura", "#B91", "#CAT"])

post(data="2027-01-12", tipo="D", selo="JÁ TINHA O PROBLEMA ANTES?", kicker="DOENÇA OCUPACIONAL",
 titulo="Já tinha ==problema na coluna== e o trabalho piorou", quem="Quem ouviu que 'é problema antigo, não é do trabalho' precisa ler.",
 dor="A coluna (ou outro problema) que você já tinha piorou no serviço",
 big="PODE", label="contar, sim.",
 ps=["O trabalho **não precisa ser a única causa**. Se ele **contribuiu** para piorar, pode equiparar a acidente de trabalho.", "O nome disso é **concausa**."],
 src="Lei 8.213/91, art. 21, I", n=["A resposta da lei", "A frase que engana", "O que piora a coluna", "O que a empresa deveria fazer", "Provas da piora", "E o prazo?"],
 c_title="Doença ==antiga== conta?", c1=("PODE CONTAR", "se o trabalho piorou", ["Peso e postura ruim todo dia", "Crises que vieram com o serviço", "Piora mostrada em exames"]),
 c2=("EM REGRA, NÃO", "sem contribuição", ["Sem nenhuma ligação com a tarefa", "Doença degenerativa sem piora pelo serviço", "Problema ligado só à idade"]), tip="Quem responde isso é a perícia, com base nas provas.",
 l_title="O que costuma ==piorar==", l_intro="No dia a dia do serviço:",
 l=[("package", "Carregar e levantar peso", "sacos, caixas, pacientes."), ("rotate-cw", "Torcer o tronco e repetir", "o mesmo movimento o turno todo."), ("armchair", "Ficar na mesma posição", "sentado, dirigindo ou curvado.")],
 l_src="NR-17: ergonomia",
 o_title="O que a ==empresa== deveria", o=[("ruler", "Ergonomia", "Adaptar o posto, o peso e as pausas (NR-17)."), ("stethoscope", "Acompanhar", "Exames periódicos e respeito às restrições (NR-7).")],
 o_warn="Exame admissional apto ajuda a mostrar como você entrou.",
 k_title="Provas da ==piora==", k=[("activity", "Exames antes e depois", "ressonância, raio-X, laudos"), ("clipboard-check", "ASO admissional", "mostra como você entrou"), ("camera", "Fotos e vídeos da tarefa", "peso e postura"), ("users", "Testemunhas", "colegas que fazem igual")],
 lei=("CONCAUSA", "Equipara-se o acidente ligado ao trabalho que, sem ser a causa única, contribuiu diretamente para a redução da capacidade ou para a lesão (art. 21, I)."), lei2=("PRAZO", PRAZO),
 res=["Problema antigo **não encerra** o assunto.", "Se o trabalho **piorou**, pode contar.", "Compare **exames** antes e depois.", "Guarde provas da **tarefa**. Existe **prazo**."],
 envie="quem vive com dor nas costas", cta="O trabalho ==piorou== sua coluna?",
 tags=["#dornascostas", "#herniadedisco", "#concausa"])

post(data="2027-01-13", tipo="A", selo="FICOU COM CICATRIZ OU MARCA?", kicker="DANO ESTÉTICO",
 titulo="Fiquei com ==cicatriz== do acidente de trabalho", quem="Quem se cortou, queimou ou perdeu parte do corpo precisa saber.",
 dor="Ficou com cicatriz, marca ou deformidade por acidente de trabalho",
 big="PODE", label="ter dano estético.",
 ps=["A marca permanente pode ser indenizada como **dano estético**, **além** do dano moral.", "Os dois podem ser **somados** quando dá para separar um do outro."],
 src="STJ, Súmula 387", n=["O que a Justiça permite", "Quando a empresa responde", "O que conta como marca", "Outros direitos junto", "Fotografe do jeito certo", "E o prazo?"],
 c_title="A empresa ==responde==?", c1=("PODE RESPONDER", "conforme o caso", ["Máquina sem proteção", "Falta de EPI ou treinamento", "Atividade de risco"]),
 c2=("DEPENDE", "precisa analisar", ["Sem falha e sem risco especial", "Marca que desaparece", "Culpa exclusiva comprovada"]), tip="Cada caso é avaliado pelas provas e pela perícia.",
 l_title="Pode contar como ==dano estético==", l_intro="Exemplos:",
 l=[("flame", "Queimaduras", "marcas no rosto, mãos ou corpo."), ("scissors", "Cortes e cirurgias", "cicatriz visível e permanente."), ("hand", "Amputação ou deformidade", "dedo, mão, perda de movimento visível.")],
 l_src="A gravidade é avaliada por perícia",
 o_title="Pode vir ==junto==", o=[("heart", "Dano moral", "Pelo sofrimento causado pelo acidente."), ("coins", "Dano material", "Tratamento e redução da capacidade (CC, arts. 949 e 950).")],
 o_warn="Não existe tabela de valor garantido: depende do caso.",
 k_title="Fotografe ==do jeito certo==", k=[("camera", "Fotos com data", "desde o começo e durante a cura"), ("stethoscope", "Prontuário e laudos", "cirurgias e tratamentos"), ("file-text", "CAT", "com a descrição da lesão"), ("video", "Imagens do local", "máquina, piso, proteção")],
 lei=("SÚMULA 387 DO STJ", "É lícita a cumulação das indenizações de dano estético e dano moral."), lei2=("PRAZO", PRAZO),
 res=["Marca permanente pode gerar **dano estético**.", "Pode somar com **dano moral**.", "Fotografe **com data** e guarde laudos.", "Há **prazo**: não espere a cicatriz fechar."],
 envie="quem ficou com marca", cta="Ficou com ==marca== do acidente?",
 tags=["#danoestetico", "#cicatriz", "#indenizacao"])

post(data="2027-01-14", tipo="D", selo="NÃO CONSEGUE MAIS TRABALHAR?", kicker="APOSENTADORIA",
 titulo="==Aposentadoria por invalidez== por doença do trabalho", quem="Quem não consegue mais voltar ao serviço precisa conferir o cálculo.",
 dor="Acidente ou doença do trabalho que não deixa você voltar a trabalhar",
 big="100%", label="da média.",
 ps=["Quando a incapacidade permanente vem de **acidente ou doença do trabalho**, o cálculo é de **100% da média**.", "Sem essa ligação, a regra geral começa em **60%**."],
 src="EC 103/2019, art. 26, § 2º, III, e § 3º, II", n=["A diferença no cálculo", "Confira o código", "Quando ela é devida", "O que fazer se foi calculado errado", "Provas que valem dinheiro", "E o prazo?"],
 c_title="Do trabalho ou ==comum==?", c1=("DO TRABALHO", "acidentária (B92)", ["100% da média", "Ligada a acidente ou doença do serviço", "Nexo reconhecido"]),
 c2=("COMUM", "previdenciária (B32)", ["60% + 2% por ano extra", "Sem ligação com o trabalho", "Pode ser revista se o nexo existe"]), tip="Os anos extras contam acima de 20 (homem) ou 15 (mulher).",
 l_title="Para ter ==direito==", l_intro="A perícia do INSS avalia:",
 l=[("ban", "Incapacidade permanente", "sem possibilidade de trabalhar."), ("graduation-cap", "Sem reabilitação possível", "nem para outra função."), ("calendar", "Reavaliações", "o INSS pode chamar para nova perícia.")],
 l_src="Lei 8.213/91, art. 42",
 o_title="Se veio ==errado==", o=[("file-search", "Conferir", "Ver o código e o cálculo na carta de concessão."), ("scale", "Revisar", "Pedir o reconhecimento do nexo com o trabalho, no INSS ou na Justiça.")],
 o_warn="Revisão tem prazo e depende de prova da ligação com o trabalho.",
 k_title="Provas que ==pesam==", k=[("file-text", "Carta de concessão", "com o código do benefício"), ("clipboard-check", "CAT", "liga o caso ao trabalho"), ("stethoscope", "Laudos e prontuários", "a história da doença"), ("briefcase", "PPP e função", "o que você fazia")],
 lei=("CÁLCULO", "Incapacidade permanente por acidente de trabalho, doença profissional ou do trabalho: 100% da média (EC 103/2019, art. 26, § 3º, II)."), lei2=("QUANDO CABE", "Devida a quem é considerado incapaz e sem reabilitação possível (Lei 8.213/91, art. 42)."),
 res=["Do trabalho: **100% da média**.", "Comum: começa em **60%**.", "Confira o **código** na carta.", "Se o nexo não foi reconhecido, dá para **discutir**."],
 envie="um aposentado por invalidez", cta="Sua aposentadoria veio ==menor==?",
 tags=["#aposentadoriaporinvalidez", "#INSS", "#doencaocupacional"])

post(data="2027-01-15", tipo="A", selo="SE MACHUCOU AJUDANDO FORA DA FUNÇÃO?", kicker="ACIDENTE DE TRABALHO",
 titulo="Fui ajudar e ==me machuquei fora da minha função==", quem="Quem 'só deu uma força' no serviço precisa saber.",
 dor="Se machucou ajudando em tarefa que não era sua",
 big="PODE", label="ser acidente.",
 ps=["Ajudar **espontaneamente** para evitar prejuízo ou dar proveito à empresa **também equipara a acidente de trabalho**.", "Vale **mesmo fora** do local e do horário."],
 src="Lei 8.213/91, art. 21, IV, b", n=["A lei protege quem ajuda", "O limite dessa regra", "Exemplos do dia a dia", "O que a empresa deve", "Prove o motivo da ajuda", "E o prazo?"],
 c_title="Essa ajuda ==conta==?", c1=("CONTA", "em regra", ["Socorrer carga que ia cair", "Cobrir uma urgência do setor", "Fazer o que a chefia pediu"]),
 c2=("DEPENDE", "precisa analisar", ["Favor pessoal para um colega", "Brincadeira no serviço", "Sem proveito para a empresa"]), tip="O que importa é a ligação com o interesse da empresa.",
 l_title="Acontece ==assim==", l_intro="Situações comuns:",
 l=[("package", "Ajudou a descarregar", "mesmo sendo de outro setor."), ("wrench", "Tentou destravar a máquina", "para a produção não parar."), ("droplets", "Conteve vazamento", "para evitar prejuízo.")],
 l_src="Cada situação é analisada pelas provas",
 o_title="O que a ==empresa== deve", o=[("file-text", "Registrar", "Emitir a CAT até o 1º dia útil seguinte (art. 22)."), ("graduation-cap", "Orientar", "Treinar e avisar sobre riscos das tarefas.")],
 o_warn="'Não era sua função' não apaga o acidente. Indenização depende do caso.",
 k_title="Prove o ==motivo==", k=[("users", "Testemunhas", "quem pediu ou viu"), ("message-square", "Mensagens do momento", "pedido de ajuda ou aviso"), ("stethoscope", "Atendimento médico", "conte como aconteceu"), ("video", "Câmeras", "peça antes de apagarem")],
 lei=("AJUDA ESPONTÂNEA", "Equipara-se o acidente na prestação espontânea de serviço à empresa para evitar prejuízo ou proporcionar proveito (art. 21, IV, b)."), lei2=("PRAZO", PRAZO),
 res=["Ajuda que beneficia a empresa **pode contar**.", "Exija a **CAT**.", "Conte ao médico **como aconteceu**.", "Guarde **testemunhas e mensagens**."],
 envie="quem vive quebrando galho", cta="Se machucou ==ajudando==?",
 tags=["#CAT", "#direitodotrabalhador", "#acidente"])

def plain(s): return s.replace("==", "").replace("**", "")

def specs(p, foto):
    t = p["titulo"]; n = p["n"]
    nome = "doença ocupacional" if p["tipo"] == "D" else "acidente de trabalho"
    def cards(c, ok): return {"code": c[0], "tag": c[1], "ok": ok, "items": [{"y": ok, "text": x} for x in c[2]]}
    slides = [
     {"type": "cover", "photo": f"fotos/jackson-{foto}.jpg", "pos": FOTOS[foto], "sticker": p["selo"], "kicker": p["kicker"], "title": t,
      "chip": "1 minuto de leitura · e o que fazer", "next": n[0]},
     {"type": "big", "bg": "gold", "icon": "scale", "kicker": "RESPOSTA CURTA", "big": p["big"], "big_label": p["label"], "paragraphs": p["ps"], "src": p["src"], "next": n[1]},
     {"type": "cards", "title": p["c_title"], "cards": [cards(p["c1"], True), cards(p["c2"], False)], "tip": p["tip"], "next": n[2]},
     {"type": "list", "bg": "light", "title": p["l_title"], "intro": p["l_intro"], "items": [{"icon": i, "b": b, "span": s} for i, b, s in p["l"]], "src": p["l_src"], "next": n[3]},
     {"type": "options", "title": p["o_title"], "options": [{"icon": i, "b": b, "span": s} for i, b, s in p["o"]], "warn": p["o_warn"], "next": n[4]},
     {"type": "checklist", "bg": "light", "sticker": "SALVE ESTA LISTA", "kicker": "O QUE GUARDAR", "title": p["k_title"], "items": [{"icon": i, "t": a, "small": s} for i, a, s in p["k"]], "next": n[5]},
     {"type": "facts", "icon": "scale", "kicker": "BASE LEGAL", "title": "O que a lei ==diz==", "items": [
        {"icon": "gavel", "label": p["lei"][0], "text": p["lei"][1]},
        {"icon": "hourglass" if p["lei2"][0] == "PRAZO" else "shield-check", "label": p["lei2"][0], "text": p["lei2"][1], "key": True}], "next": "O resumo para salvar"},
     {"type": "summary", "bg": "gold", "title": "Resumo em ==10 segundos==", "items": p["res"], "share": "Envie para " + p["envie"], "next": "Fale comigo no WhatsApp"},
     {"type": "cta", "photo": "fotos/jackson-mesa-sorrindo_cta.jpg", "title": p["cta"], "text": "Me chama no WhatsApp e conte o seu caso. Eu analiso com você.", "follow": "Siga para saber seus direitos"},
    ]
    return {"oab": "OAB/MG 211.217", "story": True, "video_cover": True, "seed": p["data"], "slides": slides}

def low(x): return x if x[:2] == x[:2].upper() else x[0].lower() + x[1:]
def up(x): return x[0].upper() + x[1:]

def legenda(p):
    nome = "doença ocupacional" if p["tipo"] == "D" else "acidente de trabalho"
    tag = "#advogadodoencaocupacional" if p["tipo"] == "D" else "#advogadoacidentedetrabalho"
    ok = "; ".join(low(x) for x in p["c1"][2])
    body = [
     f'{plain(p["titulo"]).rstrip(".")}{"" if plain(p["titulo"]).endswith("?") else "?"} {p["quem"]}', "",
     f'📲 {p["dor"]}? Me chama no WhatsApp {WA} ou comente DIREITO que eu te mando o link no direct.', "",
     " ".join(plain(x) for x in p["ps"]) + f' ({p["src"]})', "",
     f'✅ {plain(p["c1"][0]).capitalize()}: {ok}.',
     "🔎 " + up("; ".join(f"{low(b)} ({s.rstrip('.')})" for _, b, s in p["l"])) + ".",
     "🏢 " + " ".join(f"{b}: {s}" for _, b, s in p["o"]),
     f'⚠️ {p["o_warn"]}',
     "🗂️ Guarde: " + ", ".join(low(a) for _, a, _ in p["k"]) + ".",
     PRAZO_LEG, "",
     "📌 Salve para consultar depois.", f'📤 Envie para {p["envie"]}.',
     "💬 Comente DIREITO que eu te mando o meu WhatsApp no direct.",
     f'📲 WhatsApp: {WA} · 🌐 jacksonbueno.adv.br',
     f'👉 Siga @jacksonbueno.adv para saber seus direitos.', "",
     f'👨‍⚖️ Dr. Jackson Bueno · Advogado de acidente de trabalho e doença ocupacional · OAB/MG 211.217 · BH, interior de MG e todo o Brasil', "",
     " ".join([tag] + p["tags"] + ["#" + nome.replace(" ", "").replace("ç", "c")]).replace("#doençaocupacional", "#doencaocupacional")]
    tags = body[-1].split()
    seen = []
    for x in tags:
        x = x.replace("ç", "c")
        if x not in seen: seen.append(x)
    body[-1] = " ".join(seen[:5])
    return "\n".join(body) + "\n"

def alts(p, sp):
    out = []
    for s in sp["slides"]:
        partes = [s.get("title", ""), s.get("big", ""), s.get("big_label", "")] + s.get("paragraphs", [])
        for it in s.get("items", []):
            partes.append(it if isinstance(it, str) else f'{it.get("b") or it.get("t") or it.get("label")}: {it.get("span") or it.get("small") or it.get("text")}')
        for c in s.get("cards", []):
            partes.append(f'{c["code"]}: ' + ", ".join(i["text"] for i in c["items"]))
        for o in s.get("options", []):
            partes.append(f'{o["b"]}: {o["span"]}')
        out.append((plain(" ".join(x for x in partes if x)) + " | " + plain(p["titulo"]))[:950])
    out[-1] += " Advogado de acidente de trabalho e doença ocupacional em BH, interior de MG e todo o Brasil."
    return out

if __name__ == "__main__":
    fotos = list(FOTOS)
    for i, p in enumerate(P):
        d = RAIZ / "posts" / p["data"]
        if (d / "publicado.txt").exists(): continue
        d.mkdir(parents=True, exist_ok=True)
        sp = specs(p, fotos[i])
        (d / "spec.json").write_text(json.dumps(sp, ensure_ascii=False, indent=1), encoding="utf-8")
        leg = legenda(p)
        (d / "legenda.txt").write_text(leg, encoding="utf-8")
        (d / "alt.json").write_text(json.dumps(alts(p, sp), ensure_ascii=False, indent=1), encoding="utf-8")
        print(p["data"], len(leg))
