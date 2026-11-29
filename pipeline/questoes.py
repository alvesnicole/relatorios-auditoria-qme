Q1 = {
"enunciado": """
O engenheiro-chefe de uma empresa de desenvolvimento de software está atribuindo funcionários a cada um dos três novos projetos, identificados como Projeto 1, Projeto 2 e Projeto 3. Exatamente dois dos funcionários seguintes devem ser atribuídos a cada um dos projetos: Alice, Bia, Clara, Denise, Eduardo e Felipe. Cada funcionário deve trabalhar em um único projeto. Alice, Bia e Clara são engenheiras sênior; os demais são engenheiros júnior. Alice, Denise e Eduardo falam inglês, os demais não falam inglês. O engenheiro-chefe deve atribuir os funcionários aos projetos de acordo com os seguintes requisitos: • pelo menos uma engenheira sênior deve trabalhar em cada projeto; • pelo menos um funcionário que fale inglês deve trabalhar em cada projeto; • Denise somente pode trabalhar no Projeto 1 ou no Projeto 2.

Qual das seguintes listas seguintes é uma atribuição válida de funcionários aos projetos?
""",
"alternativas": """
A) Denise e Felipe Eduardo e Bia Alice e Clara
B) Denise e Bia Eduardo e Felipe Alice e Clara
C) Eduardo e Clara Denise e Bia Alice e Felipe
D) Eduardo e Clara Alice e Bia Denise e Felipe
E) Alice e Felipe Denise e Eduardo Bia e Clara
""",
"gabarito": "C"
}
Q1["enunciado_e_alternativas"] = Q1["enunciado"] + "\n\n" + Q1["alternativas"]

Q2 = {
"enunciado": """
O diretor de uma escola está planejando a utilização do laboratório de computação para a semana de provas práticas. As provas ocorrerão entre os dias 1 e 5 (inclusive) do último mês de aulas, com duas provas agendadas para cada dia. Das dez provas que serão agendadas, quatro são do prof. Rui, duas da profa. Sônia, duas do prof. Téo, um do prof. Udo e uma da profa. Vera. As provas devem ser agendadas obedecendo às seguintes restrições: • duas provas de um mesmo professor ou professora não podem ser agendadas para o mesmo dia, exceto para o dia 3, quando serão agendadas duas provas do prof. Rui; • a prova da profa. Vera será agendada para o dia 5; • nenhuma prova da profa. Sônia pode ser agendada para o mesmo dia de uma prova do prof. Rui.

Qual dos seguintes pares provas pode ser agendado para dia 1?
""",
"alternativas": """
A) Duas provas do prof. Rui
B) Duas provas da profa. Sônia
C) Uma prova do prof. Rui e uma prova da profa. Sônia
D) Uma prova do prof. Rui e uma prova do prof. Udo
E) Uma prova do prof. Udo e uma prova da profa. Vera
""",
"gabarito": "D"
}
Q2["enunciado_e_alternativas"] = Q2["enunciado"] + "\n\n" + Q2["alternativas"]

Q3 = {
"enunciado": """
Atualmente existe um grande número de diferentes linguagens de programação: Java, Pascal, C, e muitas outras. Essas linguagens são utilizadas para programar computadores e têm regras muito estritas. Em uma determinada linguagem de programação, um comando é definido como uma sequência de cinco palavras, de tal forma que • cada palavra deve conter pelo menos cinco letras, sendo que não mais do que duas podem ser vogais (a, e, i, o, u); • uma palavra não pode iniciar com as letras c, q ou z; • considere a sequência de cinco letras formadas pela primeira letra de cada uma das cinco palavras; essas letras devem ser consecutivas na ordem alfabética (abcdefghijklmnopqrstuvwxyz).

Qual das seguintes alternativas é um comando válido?
""",
"alternativas": """
A) abrir brincar durar entrar faltar
B) junto kremlim livrar missa nariz
C) nenhum olhar perder querer roncar
D) rosnar subir trincar urrar voar
E) falar gravar hertz jorrar kodak
""",
"gabarito": "B"
}
Q3["enunciado_e_alternativas"] = Q3["enunciado"] + "\n\n" + Q3["alternativas"]

Q4 = {
"enunciado": """
A estrada entre Abrigo e Feliciana é a única ligação terrestre entre essas duas cidades. Ela atravessa todo o extenso cerrado de Mato Baixo, sem passar por nenhuma outra cidade. Assim, os motoristas têm que se preocupar em escolher bem em quais dos postos de gasolina irão colocar combustível, sob pena de ficar parado no meio do caminho por “pane seca” (falta de combustível). Há um posto de combustível em Abrigo, um em Feliciana, e outros quatro postos ao longo da estrada entre as duas cidades. O combustível nos postos de Abrigo e Feliciana é mais barato do que nos outros quatro postos ao longo da estrada, de forma que os motoristas preferem encher o tanque no posto da cidade antes de uma viagem entre as duas cidades. O preço do combustível é igual para os quatro postos ao longo da estrada. Os seis postos são identificados pelas letras A (posto em Abrigo), B, C, D, E e F (posto em Feliciana). A distância entre o posto de Abrigo e o posto de Feliciana é de 430 kilometros. Considerando como ponto inicial o posto da cidade de Abrigo, os postos estão localizados nos kilometros 0 (posto de Abrigo), 33, 108, 171, 332 e 430 (posto de Feliciana). Alan quer viajar entre as duas cidades com sua motocicleta, que tem um tanque com capacidade de 8 litros, e necessita de sua ajuda para planejar a viagem.

Considere que a motocicleta de Alan percorre 24 kilometros por litro de combustível. Se Alan vai viajar de Abrigo a Feliciana, e já encheu o tanque de sua motocicleta no posto de Abrigo, qual das seguintes alternativas é verdadeira?
""",
"alternativas": """
A) Alan deve abastecer em ao menos três outros postos
B) Alan certamente vai ter uma pane seca durante a viagem
C) Alan deve abastecer obrigatoriamente no posto C
D) Alan deve abastecer obrigatoriamente no posto D
E) Alan deve abastecer em todos os outros postos
""",
"gabarito": "D"
}
Q4["enunciado_e_alternativas"] = Q4["enunciado"] + "\n\n" + Q4["alternativas"]

Q5 = {
"enunciado": """
A escola está preparando uma excursão, e os pais também estão convidados. Para levar pais e alunos foram contratados sete ônibus, identificados como A, B, C, D, E, F e G. Para permitir uma maior escolha das famílias, os sete ônibus deverão partir cada um em horário diferente, seguindo as seguintes restrições: • os ônibus devem partir sábado, nos seguintes horários: 6:00, 7:00, 8:00, 9:00, 10:00, 11:00 e 12:00; • o ônibus A deve partir às 6:00; • o ônibus E deve partir após o ônibus C e também após o ônibus B; • os ônibus D, F e G devem partir em horários consecutivos, nessa ordem.

Se o ônibus G for escalado para partir às 9:00, o ônibus E deve ser escalado para partir às
""",
"alternativas": """
A) 07:00
B) 08:00
C) 10:00
D) 11:00
E) 12:00
""",
"gabarito": "E"
}
Q5["enunciado_e_alternativas"] = Q5["enunciado"] + "\n\n" + Q5["alternativas"]

Q6 = {
"enunciado": """
Uma empresa está instalada no primeiro, segundo, terceiro e quarto andares de um prédio de escritórios. Três analistas de sistemas, Alice, Bia e Clara, com cargos de analista sênior e analista junior, trabalham na empresa, e devem ser alocadas nos andares de acordo com as seguintes restrições: • nem todos os analistas têm o mesmo cargo; • cada andar da empresa pode ter apenas uma analista alocada; • Alice é alocada no quarto andar; • Bia é analista sênior; • Bia é alocada em algum andar acima do andar de Clara; • Se há analista alocada no terceiro andar, então tal analista tem o mesmo cargo que a analista do quarto andar.

Qual das seguintes afirmações é necessariamente falsa?
""",
"alternativas": """
A) Bia é alocada no segundo andar.
B) Bia é alocada no terceiro andar.
C) Clara é alocada no primeiro andar.
D) Clara é alocada no segundo andar.
E) Clara é alocada no terceiro andar.
""",
"gabarito": "E"
}
Q6["enunciado_e_alternativas"] = Q6["enunciado"] + "\n\n" + Q6["alternativas"]

Q7 = {
"enunciado": """
Maria tem um grande quintal e resolveu fazer uma horta, que terá três ou quatro canteiros. Em cada canteiro, apenas um tipo de hortaliça será plantada. Exatamente os mesmos canteiros que forem utilizados no primeiro ano serão também utilizados no segundo ano, mas em nenhum canteiro a mesma hortaliça será plantada por dois anos consecutivos. Para cada canteiro, Maria vai escolher entre cinco possíveis hortaliças, sendo duas verduras (alface e repolho) e três legumes (beterraba, cenoura e nabo). O plantio deve ser feito de acordo com as seguintes condições: • em qualquer ano, pelo menos um dos canteiros deve ter um legume (beterraba, cenoura e nabo); • no ano seguinte ao que nabo é plantado em um canteiro, uma verdura (alface ou repolho) deve ser plantada nesse canteiro.

Em um ano em que nabo não é plantado, qual das seguintes afirmações é necessariamente verdadeira?
""",
"alternativas": """
A) Maria plantará ou alface ou repolho, mas não os dois nesse ano.
B) Maria plantará beterraba, ou cenoura, ou ambas nesse ano.
C) Maria plantará tanto alface como repolho nesse ano.
D) Maria plantará tanto alface como nabo nesse ano.
E) Maria plantará apenas uma hortaliça, que será ou beterraba ou repolho nesse ano.
""",
"gabarito": "B"
}
Q7["enunciado_e_alternativas"] = Q7["enunciado"] + "\n\n" + Q7["alternativas"]

Q8 = {
"enunciado": """
A polícia desconfia que uma casa frequentada por quatro pessoas, identificadas como Juca, Kiko, Lia e Mel, é utilizada para clonagem de telefones celulares e cartões de crédito. Montou-se então uma operação de vigilância, que obteve as seguintes informações: • a cada dia, os suspeitos entram e posteriormente saem da casa exatamente uma vez; • um suspeito nunca entra ou sai da casa com outro suspeito; • nenhum dos suspeitos sai da casa na mesma posição (primeira, segunda, terceira e quarta) em que entrou na casa; • tanto entrando como saindo do prédio, Kiko sempre precede Lia.

Qual das seguintes opções abaixo contém uma ordem de saída da casa que poderia ser verdadeira em um dia em que os suspeitos entram na casa na ordem Mel, Juca, Kiko, Lia?
""",
"alternativas": """
A) Juca, Kiko, Lia, Mel
B) Juca, Kiko, Mel, Lia
C) Kiko, Juca, Lia, Mel
D) Lia, Mel, Juca, Kiko
E) Mel, Kiko, Lia, Juca
""",
"gabarito": "A"
}
Q8["enunciado_e_alternativas"] = Q8["enunciado"] + "\n\n" + Q8["alternativas"]

Q9 = {
"enunciado": """
Um arqueólogo finalmente encontrou a submersa cidade de Atlântida. Depois de uma rápida exploração no lugar, ficou muito feliz ao encontrar várias barras de metais valiosos num dos templos. Existem quatro barras: Platina, Ouro, Prata e Bronze; e cada uma pesa 2 quilos. A sequência está ordenada da mais valiosa (Platina) para a menos valiosa (Bronze). O arqueólogo possui apenas uma bolsa para levar as barras para seu barco de pesquisas e existem algumas condições: • A bolsa suporta no máximo 5 quilos. • As barras ou são colocadas inteiras na bolsa ou não são levadas.

Quantas viagens são necessárias para o arqueólogo levar todas as barras ao barco?
""",
"alternativas": """
A) 1.
B) 2.
C) 3.
D) 4.
E) 5.
""",
"gabarito": "B"
}
Q9["enunciado_e_alternativas"] = Q9["enunciado"] + "\n\n" + Q9["alternativas"]

Q10 = {
"enunciado": """
Cinco irmãos: Alan, Bruno, Carlos, Douglas e Eduardo, resolvem ajudar na limpeza doméstica. Os cômodos que precisam ser limpos são: a Cozinha, a Sala, o Banheiro, o Quarto e o Quintal. A mãe deles irá escolher quem vai trabalhar em qual cômodo, mas eles só trabalham com algumas condições: • Cada irmão limpa somente um cômodo. • Eduardo não limpa o Banheiro. • Bruno só limpa a Sala ou o Quintal. • Alan limpa qualquer cômodo, mas se Carlos limpar a Cozinha, Alan irá limpar a Sala. • Douglas limpa somente o Banheiro ou a Sala.

Qual das opções abaixo é uma atribuição de tarefas válida?
""",
"alternativas": """
A) Cozinha: Bruno, Sala: Eduardo, Banheiro: Alan,Quarto: Douglas, Quintal: Carlos.
B) Cozinha: Alan, Sala: Bruno, Banheiro: Douglas,Quarto: Carlos, Quintal: Eduardo.
C) Cozinha: Carlos, Sala: Alan, Banheiro: Bruno, Quarto: Douglas, Quintal: Eduardo.
D) Cozinha: Carlos, Sala: Alan, Banheiro: Douglas, Quarto: Bruno, Quintal: Eduardo.
E) Cozinha: Carlos, Sala: Douglas, Banheiro: Bruno, Quarto: Eduardo, Quintal: Alan.
""",
"gabarito": "B"
}
Q10["enunciado_e_alternativas"] = Q10["enunciado"] + "\n\n" + Q10["alternativas"]

Q11 = {
"enunciado": """
A mãe de Lucas pediu-lhe que fosse à feira e comprasse alguns ingredientes para o almoço. A escolha poderia ser livre entre os itens: Alface, Alho, Banana, Cebola, Couve, Maçã, Pêra e Tomate; mas com algumas condições: • Lucas deve comprar Alface ou Couve, mas não ambos. • A Maçã deve ser comprada. • Se comprar Alface deve comprar também Tomate. • Lucas deve comprar Banana ou Pêra, ou ambas. • Lucas só pode comprar Cebola se comprar Alho.

Qual das opções abaixo mostra uma compra correta na feira?
""",
"alternativas": """
A) Alface - Banana - Pêra - Alho.
B) Maçã - Alface - Alho - Cebola Banana - Couve.
C) Banana - Cebola - Pêra - Couve - Maçã.
D) Alface - Pêra - Alho - Tomate - Maçã.
E) Alho - Cebola - Banana - Alface - Maçã.
""",
"gabarito": "D"
}
Q11["enunciado_e_alternativas"] = Q11["enunciado"] + "\n\n" + Q11["alternativas"]

Q12 = {
"enunciado": """
Daniel ganhou seu primeiro computador pessoal e está aprendendo a trabalhar com ele. Seu computador possui uma tela de exibição de resultados e um peculiar teclado composto de cinco teclas nomeadas “A”,“B”,“C”,“D”e “E”. Existe ainda uma memória interna, chamada “NUM”, que armazena apenas um número inteiro e possui inicialmente o valor zero. Pode ser pressionada qualquer combinação de teclas e o efeito resultante dependerá da sequência digitada. As ações associadas a cada uma são: • Se “A”é pressionada: “NUM”é inicializado com o valor dez. • Se “B”é pressionada: É armazenado em “NUM” o valor que ele possuía subtraído um. • Se “C”é pressionada: É armazenado em “NUM” o valor que ele possuía subtraído dois. • Se “D”é pressionada: É armazenado em “NUM” o valor que ele possuía somado um. • Se “E”é pressionada: É impresso na tela o valor contido em “NUM”.

Qual ordem de digitação exibe na tela a sequência “10 9 8 7”?
""",
"alternativas": """
A) “E-B-E-B-E-B-E”.
B) “A-E-B-E-B-E-B-E”.
C) “A-E-B-E-B-E”.
D) “A-E-C-E-C-E”.
E) “A-E-D-E-D-E”.
""",
"gabarito": "B"
}
Q12["enunciado_e_alternativas"] = Q12["enunciado"] + "\n\n" + Q12["alternativas"]

Q13 = {
"enunciado": """
Cinco irmãos, José, Karina, Laura, Maria e Nilo revezam-se para cuidar da quitanda da família de segunda-feira a sexta-feira. A quitanda deve ter exatamente dois irmãos trabalhando em cada dia, respeitando as seguintes condições: • cada irmão deve trabalhar pelo menos um dia; • nenhum irmão pode trabalhar três dias consecutivos; • Karina deve trabalhar na segunda-feira; • Maria deve trabalhar na quinta-feira e na sexta-feira; • José não pode trabalhar nos mesmos dias que Karina trabalhar.

Qualquer um dos irmãos pode estar trabalhando na quarta-feira, exceto:
""",
"alternativas": """
A) José
B) Karina
C) Laura
D) Maria
E) Nilo
""",
"gabarito": "D"
}
Q13["enunciado_e_alternativas"] = Q13["enunciado"] + "\n\n" + Q13["alternativas"]

Q14 = {
"enunciado": """
Num restaurante da cidade você tem à disposição oito tipos de acompanhamento, A, B, C, D, E, F, G e H, e deve escolher no mínimo quatro deles para compor o seu prato. As seguintes condições restringem a sua escolha: • se A é escolhido então B não pode ser escolhido; • se ambos C e F são escolhidos então A também é escolhido; • se D é escolhido então E também é escolhido; • se ambos F e G são escolhidos então B também é escolhido; • se H é escolhido então C também é escolhido.

Se C não é escolhido como acompanhamento então qual dos acompanhamentos também não pode ser escolhido?
""",
"alternativas": """
A) A
B) B
C) E
D) F
E) H
""",
"gabarito": "E"
}
Q14["enunciado_e_alternativas"] = Q14["enunciado"] + "\n\n" + Q14["alternativas"]

Q15 = {
"enunciado": """
Numa rede de computadores existem quatro máquinas, W, X, Y e Z. Os computadores são conectados entre si por cabos direcionados. Por um cabo ligando, por exemplo, o computador W ao computador X passam mensagens apenas do computador W para o computador X (e não do computador X para o computador W). Os cabos existentes na rede são os seguintes: • de W para X. • de W para Y. • de W para Z e de Z para W. • de X para Y e de Y para X. • de X para Z. • de Z para Y. Uma mensagem pode ir de um computador para outro utilizando apenas um cabo, ou uma sequência de cabos. Por exemplo, na rede descrita, uma mensagem pode ir de W para X utilizando um único cabo; e uma mensagem pode ir de X para W utilizando dois cabos (passando pelo computador Z).

Se uma mensagem deve ir de Y para X usando o menor n´umero de cabos possíveis, ela deve seguir:
""",
"alternativas": """
A) diretamente de Y para X.
B) passando apenas por W.
C) passando apenas por Z.
D) passando por W e depois por Z.
E) passando por Z e depois por W.
""",
"gabarito": "A"
}
Q15["enunciado_e_alternativas"] = Q15["enunciado"] + "\n\n" + Q15["alternativas"]

Q16 = {
"enunciado": """
Um funcionário de uma empresa tem seis tarefas para realizar hoje. Essas tarefas são identificadas por R, B, G, S, W e T. As tarefas não podem ser realizadas ao mesmo tempo e devem ser feitas numa ordem que obedeça às restrições abaixo. • W é realizada em algum momento após G e algum momento após T. • S é realizada em algum momento após W. • R é realizada em algum momento antes de S.

Qual das opções abaixo é uma lista completa e correta da ordem de realização das tarefas, da primeira à última?
""",
"alternativas": """
A) G, R, T, S, W, B
B) G, T, W, S, R, B
C) B, G, T, R, W, S
D) G, B, W, R, T, S
E) T, W, R, G, S, B
""",
"gabarito": "C"
}
Q16["enunciado_e_alternativas"] = Q16["enunciado"] + "\n\n" + Q16["alternativas"]

Q17 = {
"enunciado": """
Será criado um grupo de quatro astronautas para tripular um ônibus espacial que orbitará ao redor da Terra. Como candidatos existem quatro físicos: F, G, H e I, e quatro matemáticos: R, S, T e U. Para a seleção são consideradas as seguintes condições: • O grupo deve ser formado por exatamente dois físicos e dois matemáticos. • F ou G deve estar presente no grupo, mas não ambos. • Se R está no grupo então H também deve estar. • Se T está no grupo então H não pode estar.

Se R está no grupo, qual dos seguintes candidatos não pode estar?
""",
"alternativas": """
A) H.
B) I.
C) S.
D) T.
E) U.
""",
"gabarito": "B"
}
Q17["enunciado_e_alternativas"] = Q17["enunciado"] + "\n\n" + Q17["alternativas"]

Q18 = {
"enunciado": """
Um banco possui 3 caixas, A, B e C, para atender aos seus clientes. O caixa A atende 2 clientes por minuto, o caixa B atende 1,5 clientes por minuto, e o caixa C atende 0,5 clientes por minuto. Inicialmente os caixas n˜ao est˜ao atendendo ningu´em e a ﬁla de clientes est´a com 100 pessoas.

O tempo que cada um dos caixas A, B e C demora para atender um ´unico cliente ´e respectivamente de:
""",
"alternativas": """
A) 60 seg., 120 seg. e 180 seg.
B) 30 seg., 20 seg. e 60 seg.
C) 1 min., 2 min. e 2 min.
D) 30 seg., 40 seg. e 2 min.
E) 0,5 min., 20 seg. e 120 seg.
""",
"gabarito": "D"
}
Q18["enunciado_e_alternativas"] = Q18["enunciado"] + "\n\n" + Q18["alternativas"]

Q19 = {
"enunciado": """
Existem dois arquivos na internet, X e Y, que estão sendo salvos por um grupo de sete pessoas: F, G, H, I, J, K e L. • Cada uma das sete pessoas deve estar salvando o arquivo X ou o Y. • Ninguém pode salvar ambos arquivos X e Y. • F não está salvando o mesmo arquivo que G e F não está salvando o mesmo arquivo que J. • H não pode salvar o mesmo arquivo que I está salvando.

Se H salva o arquivo X, qual das seguintes afirmações é verdadeira?
""",
"alternativas": """
A) F salva o arquivo X.
B) G salva o arquivo Y.
C) I salva o arquivo Y.
D) K salva o arquivo X.
E) L salva o arquivo Y.
""",
"gabarito": "C"
}
Q19["enunciado_e_alternativas"] = Q19["enunciado"] + "\n\n" + Q19["alternativas"]

Q20 = {
"enunciado": """
Para montar seu pote de sorvete você precisa escolher cinco dos sete sabores disponíveis: T, U, V, W, X, Y e Z. As seguintes condições se aplicam à sua escolha: • Cada sabor pode no máximo ser escolhido uma vez. • W ou Z deve ser escolhido, mas não ambos. • Se Y é escolhido então V também deve ser escolhido. • Se U é escolhido então W não pode ser escolhido.

Se U for escolhido então qual deve, com certeza, ser também escolhido?
""",
"alternativas": """
A) T.
B) W.
C) X.
D) Y.
E) Z.
""",
"gabarito": "E"
}
Q20["enunciado_e_alternativas"] = Q20["enunciado"] + "\n\n" + Q20["alternativas"]

Q21 = {
"enunciado": """
Os alunos da escola resolveram organizar uma loteria de final de ano. Cada aluno paga um valor de aposta e escolhe quatro números distintos entre 1 e 20. No último dia de aulas do ano, são sorteados quatro números entre 1 e 20. O prêmio, que é o valor das apostas, é dividido entre os apostadores que acertaram os quatro números sorteados.

Se cada vencedor recebeu R$ 1.200,00 e o valor total do prêmio era de R$ 4.800,00, quantos apostadores acertaram os quatro números?
""",
"alternativas": """
A) 1
B) 2
C) 3
D) 4
E) 5
""",
"gabarito": "D"
}
Q21["enunciado_e_alternativas"] = Q21["enunciado"] + "\n\n" + Q21["alternativas"]

Q22 = {
"enunciado": """
Os alunos da escola resolveram organizar uma loteria de final de ano. Cada aluno paga um valor de aposta e escolhe quatro números distintos entre 1 e 20. No último dia de aulas do ano são sorteados quatro números entre 1 e 20. O prêmio, que é o valor das apostas, é dividido entre os apostadores que acertaram os quatro números sorteados.

Se exatamente dois apostadores acertaram os números sorteados, quais poderiam ser os números que cada um escolheu?
""",
"alternativas": """
A) 4, 7, 8, 9 e 3, 6, 7, 8
B) 3, 21, 5, 6 e 3, 21, 5, 6
C) 16, 15, 8, 4 e 16, 14, 8, 4
D) 11, 20, 19 e 11, 20, 19
E) 13, 6, 9, 1 e 9, 6, 1, 13
""",
"gabarito": "E"
}
Q22["enunciado_e_alternativas"] = Q22["enunciado"] + "\n\n" + Q22["alternativas"]

Q23 = {
"enunciado": """
Um empresário chamado Sr. Obi possui exatamente três carros em sua garagem: A, B e C. Todo dia ele dirige um e somente um dos seus carros. As seguintes regras definem suas escolhas dia a dia: • O carro A nunca pode ser dirigido por dois ou mais dias consecutivos. • O carro B nunca pode ser dirigido imediatamente após o carro C. • Se ele dirige o carro B por dois ou mais dias consecutivos, o próximo carro que ele dirigir não pode ser C. • O carro C nunca pode ser dirigido por três ou mais dias consecutivos.

Qual das alternativas abaixo apresenta uma ordem correta dos carros que o Sr. Obi dirigiu de domingo a sábado?
""",
"alternativas": """
A) A, B, A, A, C, C, A
B) A, B, A, C, B, B, A
C) A, B, B, A, B, C, C
D) B, B, A, B, C, C, B
E) A, A, A, C, C, B, C
""",
"gabarito": "C"
}
Q23["enunciado_e_alternativas"] = Q23["enunciado"] + "\n\n" + Q23["alternativas"]

Q24 = {
"enunciado": """
Uma loja de animais de estimação está vendendo caixas promocionais de ração para gato. A caixa promocional é composta de três pacotes de ração. Cada pacote de ração contém exatamente um dos cinco sabores existentes: carne, frango, vegetal, atum e sardinha. Para compor cada caixa, as seguintes regras devem ser obedecidas: • Cada caixa deve conter dois ou três sabores distintos de ração. • Uma caixa que contenha a ração de frango deve conter também uma ração de carne. • Uma caixa que contenha a ração de carne deve conter também uma ração de frango. • Uma ração de atum não pode estar numa caixa que contenha uma ração de sardinha. • Uma caixa que contenha uma ração de vegetais deve conter também uma ração de sardinha, mas uma caixa que contenha uma ração de sardinha não precisa necessariamente conter uma ração de vegetais.

Qual das seguintes alternativas apresenta um conteúdo correto para uma caixa?
""",
"alternativas": """
A) Uma ração de atum, uma de vegetais e uma de frango.
B) Uma ração de frango, uma de vegetais e uma de carne.
C) Dois pacotes de ração de vegetais e um de sardinha.
D) Três pacotes de ração sabor atum.
E) Três pacotes de ração sabor frango.
""",
"gabarito": "C"
}
Q24["enunciado_e_alternativas"] = Q24["enunciado"] + "\n\n" + Q24["alternativas"]

Q25 = {
"enunciado": """
O processador é o componente mais importante de um computador. Uma medida da velocidade de um processador é o número de operações básicas, como somas e multiplicações, que ele consegue realizar por segundo (processadores usados em computadores pessoais são capazes de realizar bilhões de operações por segundo). José Carlos está fazendo um estudo sobre as velocidades dos seguintes processadores existentes no mercado: R, S, T, U, V, X, Y e Z. Através de experimentos, José Carlos determinou as seguintes condições: • O processador X é mais veloz do que os processadores T e Z. • O processador Z é mais veloz do que os processadores T e Y. • O processador T é mais veloz do que o processador R. • O processador R é mais veloz do que o processador V. • O processador Y é mais veloz do que o processador V. • O processador U é mais veloz do que o processador R mas é mais lento do que o processador S.

Qual dos processadores seguintes pode ser o mais veloz?
""",
"alternativas": """
A) V
B) R
C) U
D) S
E) Z
""",
"gabarito": "D"
}
Q25["enunciado_e_alternativas"] = Q25["enunciado"] + "\n\n" + Q25["alternativas"]

Q26 = {
"enunciado": """
Seis alunos da escola, Alice, Bia, Rui, Maria, Jair e Silvio resolveram participar de uma competição de barco a remo. O barco tem seis bancos, numerados de 1 a 6; o banco 1 é na frente do barco, o banco 6 é na traseira do barco. Os alunos decidiram participar da competição vestindo cada um a camisa de um time de futebol: Flamengo, Corinthians, Cruzeiro, Bahia, Avaí e Sport. As seguintes condições existem em relação à posições dos alunos no barco e às camisas que eles vestem: • Há exatamente um banco entre quem veste a camisa do Sport e quem veste a camisa do Flamengo. • Quem veste a camisa do Sport senta-se imediatamente atrás de quem veste a camisa do Cruzeiro. • Quem veste a camisa do Bahia senta-se no banco 6. • Alice não se senta no banco 1. • Bia nunca vestiria a camisa do Cruzeiro nem a camisa do Sport. • O banco de Silvio é mais à frente do que o banco de Rui. • O banco de Maria é mais à frente do que o banco de Bia. • Rui veste a camisa do Flamengo e seu banco é mais à frente do que os bancos de Jair e Maria. • O banco de Alice é imediatamente à frente do banco de Bia. • Bia senta-se no banco 5 ou no banco 6.

Se Alice ocupa o banco 4, que camisa Jair deve necessariamente vestir?
""",
"alternativas": """
A) do Corinthians
B) do Avaí
C) do Bahia
D) do Cruzeiro
E) do Sport
""",
"gabarito": "C"
}
Q26["enunciado_e_alternativas"] = Q26["enunciado"] + "\n\n" + Q26["alternativas"]

Q27 = {
"enunciado": """
O professor de informática da escola inventou uma nova modalidade de competição, que ele denominou de Rali de Informática. Beto, Chico, Davi e Enzo se inscreveram para participar do primeiro Rali de Informática da escola. Nesse tipo de prova, realizada em turnos, apenas um computador é utilizado. A cada turno, os competidores devem completar uma tarefa, que envolve utilizar o computador para buscar informações na Internet e efetuar cálculos. Um competidor é eliminado quando não consegue completar a tarefa no tempo determinado pelo professor (o competidor eliminado não participa dos turnos seguintes). Como há apenas um computador, os competidores são inicialmente ordenados em uma la que determina a ordem em que eles realizam a tarefa. A ordem dos competidores na la é alterada ao nal de cada turno, de acordo com uma das seguintes regras: • Regra X: o competidor em terceiro lugar na la é colocado na posição imediatamente à frente do competidor que estava em segundo lugar na la. • Regra Y: o competidor em terceiro lugar na la é colocado na posição imediatamente à frente do competidor que estava em primeiro lugar na la. • Regra Z: o competidor em último lugar na la é colocado em primeiro lugar. A regra a ser utilizada em cada turno é escolhida pelo próprio professor, mas se uma regra envolve o movimento de um competidor que foi eliminado, essa regra não pode ser usada (por exemplo, se Beto é o terceiro da la em um turno e é eliminado nesse turno, a regra X não pode ser utilizada).

Se a ordem em um turno é Beto, Chico, Davi e Enzo, e nenhum competidor é eliminado nesse turno, qual das alternativas abaixo pode ser uma ordem possível para o próximo turno?
""",
"alternativas": """
A) Davi, Chico, Beto e Enzo
B) Davi, Beto, Enzo e Chico
C) Davi, Beto, Chico e Enzo
D) Beto, Chico, Enzo e Davi
E) Beto, Davi, Enzo e Chico
""",
"gabarito": "C"
}
Q27["enunciado_e_alternativas"] = Q27["enunciado"] + "\n\n" + Q27["alternativas"]

Q28 = {
"enunciado": """
O Congresso da Sociedade Brasileira de Computação (CSBC) é um dos maiores eventos cientí cos do país. Todos os anos, mais de dois mil participantes, muitos deles pesquisadores, professores e alunos de computação, se reúnem para debater questões da área de computação. Este ano o presidente da SBC decidiu levar uma comitiva de cinco competidores da OBI para participar do CSBC. Os cinco competidores da OBI serão selecionados entre três participantes da modalidade Programação Nível Júnior (F, G e H), três participantes da modalidade Programação Nível 1 (K, L e M) e três participantes da modalidade Programação Nível 2 (P, Q e R). A comitiva deve incluir ao menos um competidor de cada um desses três níveis, e as seguintes condições devem ser obedecidas: • Se M for selecionado, P e R também são selecionados. • Se K for selecionado, M não é selecionado; se M for selecionado, K não é selecionado. • Se F for selecionado, K não é selecionado; se K for selecionado, F não é selecionado. • Se mais de um competidor do Nível Júnior for selecionado, então no máximo um competidor do Nível 2 é selecionado.

Qual das alternativas seguintes é uma comitiva possível?
""",
"alternativas": """
A) F, G, K, P, Q
B) G, H, K, L, M
C) G, H, K, L, R
D) H, K, M, P, R
E) H, L, M, P, Q
""",
"gabarito": "C"
}
Q28["enunciado_e_alternativas"] = Q28["enunciado"] + "\n\n" + Q28["alternativas"]

Q29 = {
"enunciado": """
Na Nlogônia, as cédulas de dinheiro são de $1,00, $3,00, $9,00, $27,00, e $81,00. Num dado momento, um vendedor possui apenas cinco cédulas, uma de cada um dos valores das cédulas existentes na Nlogônia.

Qual dos valores abaixo não é possível ser dado como troco por esse vendedor?
""",
"alternativas": """
A) $40,00
B) $35,00
C) $31,00
D) $13,00
E) $4,00
""",
"gabarito": "B"
}
Q29["enunciado_e_alternativas"] = Q29["enunciado"] + "\n\n" + Q29["alternativas"]

Q30 = {
"enunciado": """
Em uma sala há duas lousas (quadros negros), a lousa A e a lousa B. Na lousa A foi escrito o número 7 e na lousa B foi escrito o número 13. Após isso, um aluno entrou na sala, apagou o número da lousa B e em seu lugar escreveu um número igual ao número escrito na lousa A. Depois disso, outro aluno entrou na sala, apagou o número da lousa A e em seu lugar escreveu um número igual ao número atualmente escrito na lousa B.

Depois dessas mudanças, quais são os números escritos nas lousas?
""",
"alternativas": """
A) 13 na lousa A e 7 na lousa B
B) 7 na lousa A e 13 na lousa B
C) 7 na lousa A e 7 na lousa B
D) 13 na lousa A e 13 na lousa B
E) 20 na lousa A e 6 na lousa B
""",
"gabarito": "C"
}
Q30["enunciado_e_alternativas"] = Q30["enunciado"] + "\n\n" + Q30["alternativas"]

Q31 = {
"enunciado": """
César descobriu mensagens escritas com estranhos símbolos. Após analisar várias palavras, ele descobriu que a mensagem original pode ser descoberta substituindo cada símbolo por uma determinada letra, seguindo a correspondência abaixo: ♦ ▲ □ ♦ ▼ ■ ⋆ A B C L O E D A mensagem ▲▼♦♦, por exemplo, vira BOLA após a substituição. César encontrou uma nova palavra: □♦▲■♦▼

Qual a palavra formada após a substituição?
""",
"alternativas": """
A) DEDOS
B) BALEIA
C) COLADO
D) CABELO
E) BOLADA
""",
"gabarito": "D"
}
Q31["enunciado_e_alternativas"] = Q31["enunciado"] + "\n\n" + Q31["alternativas"]

Q32 = {
"enunciado": """
Iu-ki-po é um jogo de cartas que está muito popular na Nlogônia. Será realizado um torneio com os 8 melhores jogadores da região. Eles serão colocados numa arena e inicialmente será dado para cada um deles uma ﬁcha. Em toda partida desse jogo há um vencedor e um perdedor, não há empates. A qualquer momento dois jogadores podem decidir jogar uma partida. Quando isso acontece, o jogador que vence ganha 3 ﬁchas além de ganhar todas as ﬁchas do adversário, já o jogador que perde tem que sair da arena. O torneio continua até restar apenas um jogador na arena.

Quando o torneio acaba, o jogador que ganhar terá quantas ﬁchas?
""",
"alternativas": """
A) 26
B) 27
C) 28
D) 29
E) 30
""",
"gabarito": "D"
}
Q32["enunciado_e_alternativas"] = Q32["enunciado"] + "\n\n" + Q32["alternativas"]

Q33 = {
"enunciado": """
A SBC vai promover a primeira Gincana de Programação, uma competição de programação em que o competidor deve resolver cinco tarefas de programação (A, B, C, D e E), durante um ﬁnal de semana (sábado e domingo). As tarefas devem ser enviadas para a SBC, pela internet, de acordo com as seguintes regras: • Duas ou três das tarefas devem ser enviadas no sábado, as restantes no domingo. • A tarefa A não pode ser enviada no mesmo dia em que a tarefa C é enviada. • A tarefa B deve ser enviada no domingo. • A tarefa D deve ser enviada no mesmo dia em que a tarefa A é enviada. • Se a tarefa C é enviada no sábado, então a tarefa D deve ser enviada no domingo. João vai participar da competição e pediu sua ajuda para seguir as regras corretamente.

Se João quiser submeter três tarefas no sábado, elas poderiam ser:
""",
"alternativas": """
A) A, B e D
B) A, D e E
C) A, D e C
D) B, C e E
E) A, C e E
""",
"gabarito": "B"
}
Q33["enunciado_e_alternativas"] = Q33["enunciado"] + "\n\n" + Q33["alternativas"]

Q34 = {
"enunciado": """
O Zoológico de São Paulo fez uma pesquisa pela internet para escolher o nome de seu mais novo habitante, recém-nascido: um lindo e simpático bicho-preguiça. Sete nomes foram colocados na pesquisa: Buda, Fofo, Pingo, Rock, Samba, Teco e Zorro. O Zoológico ordenou os nomes de acordo com o número de votos recebidos, do mais votado para o menos votado. O ganhador ainda não foi anunciado, mas alguns dados da pesquisa foram divulgados: • Cada nome recebeu um número diferente de votos. • Buda recebeu mais votos do que Teco. • Teco recebeu mais votos do que Fofo. • Fofo recebeu mais votos do que Rock. • Samba não recebeu o menor número de votos. • Zorro recebeu menos votos do que Pingo. • Zorro recebeu mais votos do que Samba e mais votos do que Teco.

Qual das seguintes alternativas é uma possível lista completa e correta dos nomes ordenados, do mais votado ao menos votado?
""",
"alternativas": """
A) Buda, Pingo, Zorro, Samba, Fofo, Teco, Rock
B) Buda, Pingo, Zorro, Teco, Fofo, Rock, Samba
C) Pingo, Zorro, Buda, Samba, Teco, Fofo, Rock
D) Pingo, Zorro, Samba, Teco, Buda, Fofo, Rock
E) Zorro, Pingo, Buda, Teco, Samba, Fofo, Rock
""",
"gabarito": "C"
}
Q34["enunciado_e_alternativas"] = Q34["enunciado"] + "\n\n" + Q34["alternativas"]

Q35 = {
"enunciado": """
Maria inventou um jogo no qual uma “palavra” é deﬁnida como uma combinação de letras do alfabeto (note que nesse jogo uma palavra pode ser real, como novela, ou não existente, abbca). O jogo consiste em montar “sentenças” de exatamente cinco palavras que obedeçam às seguintes condições: • As cinco palavras devem ser escritas em uma única linha, da esquerda para a direita, em ordem alfabética. • A sentença pode iniciar com qualquer palavra, e cada palavra seguinte deve ser formada aplicando exatamente uma das seguintes operações sobre a palavra anterior: remover uma letra; adicionar uma letra; trocar uma letra por outra letra qualquer. • Cada palavra deve conter ao menos quatro letras diferentes. • No máximo três das palavras podem começar com uma mesma letra. • Exceto pela palavra mais à esquerda, cada palavra é formada por uma operação distinta da operação usada para formar a palavra imediatamente à esquerda (em outras palavras, uma operação não pode ser aplicada duas vezes em sequência).

Se a primeira palavra na sentença tem quatro letras, qual o maior número de letras que a quinta palavra da sentença pode ter?
""",
"alternativas": """
A) 4
B) 5
C) 6
D) 7
E) 8
""",
"gabarito": "C"
}
Q35["enunciado_e_alternativas"] = Q35["enunciado"] + "\n\n" + Q35["alternativas"]

Q36 = {
"enunciado": """
Os organizadores da OBI resolveram premiar os três melhores professores e três melhores alunos, oferecendo um passeio. Quatro passeios estavam disponíveis para escolha: Cinema, Museu, Parque e Zoológico. Os professores são Ana, Bia e Carlos; os alunos são Deco, Eda e Flávio. Todos os premiados farão o passeio hoje, após a prova da OBI. Sabe-se que: • Ao menos um professor deve fazer parte do passeio para que o passeio aconteça (ou seja, um aluno não pode fazer o passeio sozinho). • Ana só vai ao Cinema ou ao Zoológico. • Deco só vai ao Museu ou ao Parque.

Se Ana vai ao Zoológico e Deco vai ao Museu, qual das seguintes alternativas é necessariamente verdadeira?
""",
"alternativas": """
A) Carlos vai ao Cinema ou ao Parque.
B) Se Carlos vai ao Parque, Bia vai ao Museu.
C) Bia vai sozinha ao Cinema.
D) Se Bia vai ao Zoológico, Carlos vai ao Parque.
E) Se Carlos vai ao Museu, Bia vai ao Parque.
""",
"gabarito": "B"
}
Q36["enunciado_e_alternativas"] = Q36["enunciado"] + "\n\n" + Q36["alternativas"]

Q37 = {
"enunciado": """
Para comemorar o aniversário de Cíntia, ela e mais quatro amigas – Alice, Bia, Dirce e Eunice – foram almoçar juntas no restaurante da escola. As mesas são redondas e acomodam exatamente cinco pessoas. Cíntia e Dirce sentam-se uma ao lado da outra. Alice e Bia não sentam-se uma ao lado da outra.

As duas amigas sentadas ao lado de Eunice são:
""",
"alternativas": """
A) Cíntia e Alice
B) Cíntia e Dirce
C) Alice e Bia
D) Dirce e Bia
E) Alice e Dirce
""",
"gabarito": "C"
}
Q37["enunciado_e_alternativas"] = Q37["enunciado"] + "\n\n" + Q37["alternativas"]

Q38 = {
"enunciado": """
Um palíndrome é um número inteiro positivo, sem zeros à esquerda, que é o mesmo se lido da esquerda para a direita ou da direita para a esquerda. Por exemplo, os números 11 e 65256 são palíndromes, mas os números 010 e 123 não são.

A diferença entre o valor do maior palíndrome de três dígitos e o menor palíndrome de três dígitos é:
""",
"alternativas": """
A) 989
B) 888
C) 898
D) 998
E) 979
""",
"gabarito": "C"
}
Q38["enunciado_e_alternativas"] = Q38["enunciado"] + "\n\n" + Q38["alternativas"]

Q39 = {
"enunciado": """
Seis frutas – abacaxi, banana, caqui, laranja, pera e romã – vão servir de lanche para três amigos: Mario, Nei e Olga. Cada amigo vai comer exatamente duas frutas, respeitando as seguintes condições: • Se Olga come abacaxi, Mario come caqui. • Se Olga não come banana, então Nei come romã. • Mario não pode comer laranja. • Abacaxi não é comido pela mesma pessoa que come banana, nem caqui é comido pela mesma pessoa que come pera, nem laranja é comida pela mesma pessoa que come romã.

Qual das seguintes alternativas é uma possível lista de frutas e pessoas que as comem?
""",
"alternativas": """
A) Mario: banana, pera; Nei: caqui, romã; Olga: abacaxi, laranja
B) Mario: banana, romã; Nei: abacaxi, pera; Olga: caqui, laranja
C) Mario: caqui, pera; Nei: abacaxi, laranja; Olga: banana, romã
D) Mario: caqui, romã; Nei: abacaxi, pera; Olga: banana, laranja
E) Mario: abacaxi, laranja; Nei: banana, caqui; Olga: pera, romã
""",
"gabarito": "D"
}
Q39["enunciado_e_alternativas"] = Q39["enunciado"] + "\n\n" + Q39["alternativas"]

Q40 = {
"enunciado": """
Maria e Eduardo ganharam vários doces, e decidem jogar um jogo para decidir a quantidade de doces que cada um terá direito. O jogo funciona da seguinte maneira: 1. Inicialmente, um número inteiro positivo x é sorteado em uma roleta; 2. Enquanto x for maior do que zero, repete-se o procedimento: • Se x for par, Eduardo pega um doce e divide x por dois; • Caso contrário, Maria pega um doce e subtrai 1 de x; • Volta-se ao passo 2 com o novo valor de x;

Para que Eduardo tenha a maior vantagem possível sobre Maria, ou seja, para que ele ganhe uma quantidade de doces que seja maior do que a de Maria pela maior diferença possível, qual deve ser o valor de x sorteado, entre os valores abaixo?
""",
"alternativas": """
A) 32
B) 9
C) 51
D) 17
E) 20
""",
"gabarito": "A"
}
Q40["enunciado_e_alternativas"] = Q40["enunciado"] + "\n\n" + Q40["alternativas"]

Q41 = {
"enunciado": """
Para comemorar o aniversário de Cláudio, ele e mais quatro amigos – Alberto, Beto, Dino e Eurico – foram almoçar juntos no restaurante da escola. As mesas são redondas e acomodam exatamente cinco pessoas. Cláudio e Dino sentam-se um ao lado do outro. Alberto e Beto não sentam-se um ao lado do outro.

Os dois amigos sentados ao lado de Eurico são:
""",
"alternativas": """
A) Alberto e Beto
B) Cláudio e Dino
C) Dino e Beto
D) Cláudio e Alberto
E) Alberto e Dino
""",
"gabarito": "A"
}
Q41["enunciado_e_alternativas"] = Q41["enunciado"] + "\n\n" + Q41["alternativas"]

Q42 = {
"enunciado": """
Uma equipe de meninas está participando de uma gincana preparada pelos professores da escola. Depois de muitas peripécias, elas ﬁnalmente encontraram o cofre escondido que contém a última tarefa a ser resolvida. Mas o cofre está protegido com um cadeado digital que é aberto somente se uma senha de quatro letras for digitada. Junto ao cofre elas encontraram também um pedaço de papel com as letras Xkzk. Inicialmente elas pensaram que essa era a senha, mas o cofre não abriu. No entanto, elas tinham certeza de que as quatro letras encontradas eram a chave para o enigma. Depois de pensar um pouco elas perceberam que os nomes das cinco meninas da equipe tinham exatamente quatro letras. Seria essa a ligação com as letras encontradas? Não demorou muito para elas abrirem o cofre, pois a senha era mesmo o nome de uma das meninas.

Qual era a senha do cofre?
""",
"alternativas": """
A) Anna
B) Lisa
C) Nina
D) Iris
E) Nara
""",
"gabarito": "E"
}
Q42["enunciado_e_alternativas"] = Q42["enunciado"] + "\n\n" + Q42["alternativas"]

Q43 = {
"enunciado": """
No tradicional Show de Talentos da escola os alunos podem apresentar-se para mostrar suas diversas habilidades. Vale tudo: música, drama, malabarismo,... Este ano, sete alunos (A, B, C, D, E, F e G) estão inscritos. Cada aluno se apresentará uma única vez, em um dos sete turnos do Show, numerados de 1 a 7. As seguintes restrições devem ser obedecidas para decidir a ordem de apresentação: • A deve apresentar-se no turno 3 ou no turno 5. • F não pode se apresentar nem no turno 4 nem no turno 6. • Se D se apresentar no turno 1, C deve se apresentar no turno 2. • Se E se apresentar no turno 4, F deve se apresentar no turno 5. • B deve se apresentar no turno imediatamente após o turno em que C se apresentar.

Qual das alternativas abaixo é uma ordem válida para as apresentações?
""",
"alternativas": """
A) F,B,C,G,A,D,E
B) F,D,E,G,A,C,B
C) F,D,A,E,C,B,G
D) C,B,A,G,E,F,D
E) C,B,F,A,G,E,D
""",
"gabarito": "B"
}
Q43["enunciado_e_alternativas"] = Q43["enunciado"] + "\n\n" + Q43["alternativas"]

Q44 = {
"enunciado": """
A escola decidiu realizar todas as provas dos exames ﬁnais em um único dia. São sete disciplinas, identiﬁcadas como A, B, C, D, E, F e G. Cada exame vai durar 50 minutos, de forma que eles podem ser alocados de hora em hora. Devido a problemas dos professores, as seguintes restrições devem ser obedecidas: • Os exames serão num sábado, nos horários 6:00, 7:00, 8:00, 9:00, 10:00, 11:00 e 12:00. • A disciplina A deve ter seu exame às 6:00. • O exame da disciplina E deve ser após o exame da disciplina C e também após o exame da disciplina B. • O exames das disciplinas D, F e G devem ser em horários consecutivos, nessa ordem.

Se o exame da disciplina G for às 9:00, o exame da disciplina E deve ser:
""",
"alternativas": """
A) 7:00
B) 8:00
C) 10:00
D) 11:00
E) 12:00
""",
"gabarito": "E"
}
Q44["enunciado_e_alternativas"] = Q44["enunciado"] + "\n\n" + Q44["alternativas"]

Q45 = {
"enunciado": """
Uma segunda torneira será instalada na fonte, também com ﬂuxo constante e o dobro de ﬂuxo da primeira torneira, de tal forma que o tempo de enchimento de cada caminhão com a segunda torneira é a metade quando comparado com a primeira torneira. Sabendo que um caminhão só pode utilizar uma torneira por vez, mas que ambas as torneiras podem ser utilizadas para encher dois caminhões simultaneamente,

qual o tempo mínimo para encher todos os caminhões?
""",
"alternativas": """
A) 50
B) 65
C) 70
D) 75
E) 110
""",
"gabarito": "C"
}
Q45["enunciado_e_alternativas"] = Q45["enunciado"] + "\n\n" + Q45["alternativas"]

Q46 = {
"enunciado": """
O Centro Acadêmico da escola está organizando um torneio de tenis de mesa entre os alunos, em que 37 meninos e meninas se inscreveram. O torneio vai ser feito em turnos de jogos eliminatórios. Mais precisamente, em cada turno um sorteio será feito entre os participantes que ainda não tenham sido eliminados para determinar quem joga contra quem. Em cada partida o perdedor é eliminado, e o processo se repete até que haja apenas um jogador não eliminado, que será declarado campeão (ou campeã) do torneio.

Quantos jogos serão jogados até o ﬁnal do torneio?
""",
"alternativas": """
A) 18
B) 36
C) 37
D) 38
E) 74
""",
"gabarito": "B"
}
Q46["enunciado_e_alternativas"] = Q46["enunciado"] + "\n\n" + Q46["alternativas"]

Q47 = {
"enunciado": """
João está contruindo uma cerca com postes e traves, como nos diagramas abaixo. Diagrama 1 2 postes, 3 traves Diagrama 3 4 postes, 9 traves Diagrama 2 3 postes, 6 traves

Quantas traves terá uma cerca com seis postes?
""",
"alternativas": """
A) 6
B) 9
C) 12
D) 15
E) 18
""",
"gabarito": "D"
}
Q47["enunciado_e_alternativas"] = Q47["enunciado"] + "\n\n" + Q47["alternativas"]

Q48 = {
"enunciado": """
O Brasil trava uma batalha contra o mosquito Aedes Aegypti, transmissor de várias doenças. Um laboratório de pesquisas está desenvolvendo um método para determinar se um paciente está infectado com virus de Chicungunha, Denque ou Zika, utilizando uma amostra de sangue do paciente e dois novos testes, chamados de teste X e teste Z. O laboratório determinou, através de experimentos, que: • Uma amostra mantém a cor adquirida em um teste a menos que outro teste posterior altere a cor da amostra. • O teste X faz a amostra adquirir cor verde se esta contém o virus Chicungunha ou o virus Dengue, ou ambos. • O teste X faz a amostra adquirir cor laranja se esta não contém nem o virus Chicungunha nem o virus Dengue. • O teste Z faz a amostra adquirir cor roxa se esta contém o virus Zika; se a amostra não contém o virus Zika, ela permanece com a mesma cor que tinha antes da aplicação do teste Z.

Uma amostra que contenha o virus Chicungunha e o virus Dengue mas não contenha o virus Zika adquirirá que sequência de cores, a primeira após o teste X ser aplicado, e a segunda após o teste Z ser aplicado?
""",
"alternativas": """
A) laranja, roxo
B) verde, roxo
C) laranja, vermelho
D) laranja, laranja
E) verde, verde
""",
"gabarito": "E"
}
Q48["enunciado_e_alternativas"] = Q48["enunciado"] + "\n\n" + Q48["alternativas"]

Q49 = {
"enunciado": """
Um pirata quer transportar, do seu navio para a sua ilha secreta, quatro arcas repletas de tesouros roubados: uma arca com Diamantes, uma arca com Esmeraldas, uma arca com Moedas de Ouro e uma arca com Moedas de Prata. Cada uma das arcas pesa 80 quilos, e o valor das arcas são diferentes entre si, sendo que a arca com Diamantes é a mais valiosa, seguida da arca com Esmeraldas, seguida da arca com Moedas de Ouro, seguida da arca com Moedas de Prata, que é a menos valiosa. O pirata tem apenas um barquinho para levar as arcas do navio para a ilha, e existem duas restrições: • o barquinho pode carregar, além do pirata, no máximo 200 quilos. • as arcas estão lacradas e não podem ser abertas; assim, o pirata deve levar a arca inteira no barquinho ou não levar a arca. Nas questões abaixo, considere que uma viagem compreende o trajeto navio-ilha-navio.

Quantas viagens são necessárias para o pirata levar todas as arcas para a ilha secreta?
""",
"alternativas": """
A) 1
B) 2
C) 3
D) 4
E) 5
""",
"gabarito": "B"
}
Q49["enunciado_e_alternativas"] = Q49["enunciado"] + "\n\n" + Q49["alternativas"]

Q50 = {
"enunciado": """
Um condomínio composto por exatamente seis casas, R, S, W, X, Y e Z, decidiu pintar todas as casas, com a condição de que casas vizinhas não podem ter a mesma cor. As únicas casas vizinhas são as seguintes: • R, S, X e Y são vizinhas de W. • X é vizinha de Y. • R e S são vizinhas de Z.

Qual dos seguintes pares são casas que devem ter cores diferentes uma da outra?
""",
"alternativas": """
A) R e X
B) S e X
C) S e Z
D) X e Z
E) Y e Z
""",
"gabarito": "C"
}
Q50["enunciado_e_alternativas"] = Q50["enunciado"] + "\n\n" + Q50["alternativas"]

Q51 = {
"enunciado": """
Na famosa sanduicheria Submarino você tem à disposição oito ingredientes, A, B, C, D, E, F, G e H, e deve escolher no mínimo quatro deles para montar o seu sanduíche. Os sanduíches são muito gostosos, mas Dona Neide, a dona da sanduicheria, obriga que os clientes obedeçam às seguintes restrições: • se A é escolhido então B não pode ser escolhido. • se ambos C e F são escolhidos então A também é escolhido. • se D é escolhido então E também é escolhido. • se ambos F e G são escolhidos então B também é escolhido. • se H é escolhido então C também é escolhido.

Qual das seguintes alternativas é uma lista completa e correta de ingredientes que podem ser escolhidos?
""",
"alternativas": """
A) A, D, F, G, H
B) B, C, D, G, H
C) B, C, E, F, G
D) A, C, D, E
E) B, F, G, H
""",
"gabarito": "D"
}
Q51["enunciado_e_alternativas"] = Q51["enunciado"] + "\n\n" + Q51["alternativas"]

Q52 = {
"enunciado": """
Uma banda formada por alunos e alunas da escola está gravando um CD com exatamente sete músicas distintas – S, T, V, W, X, Y e Z. Cada música ocupa exatamente uma das sete faixas contidas no CD. Algumas das músicas são sucessos antigos de rock; outras são composições da própria banda. As seguintes restrições devem ser obedecidas: • S ocupa a quarta faixa do CD. • Tanto W como Y precedem S no CD (ou seja, W e Y estão numa faixa que é tocada antes de S no CD). • T precede W no CD (ou seja, T está numa faixa que é tocada antes de W). • Um sucesso de rock ocupa a sexta faixa do CD. • Cada sucesso de rock é imediatamente precedido no CD por uma composição da banda (ou seja, no CD cada sucesso de rock toca imediatamente após uma composição da banda). • Z é um sucesso de rock.

Qual das seguintes alternativas poderia ser a ordem das músicas no CD, da primeira para a sétima faixa?
""",
"alternativas": """
A) T, W, V, S, Y, X, Z
B) V, Y, T, S, W, Z, X
C) X, Y, W, S, T, Z, S
D) Y, T, W, S, X, Z, V
E) Z, T, X, W, V, Y, S
""",
"gabarito": "D"
}
Q52["enunciado_e_alternativas"] = Q52["enunciado"] + "\n\n" + Q52["alternativas"]

Q53 = {
"enunciado": """
Uma cidade tem exatamente cinco bairros: Areias, Brejo, Centro, Delta e Embu. Existem exatamente seis linhas de ônibus ligando os bairros, com os seguintes preços de passagens (o preço é o mesmo para a ida ou a volta): Centro – Brejo: R$ 9,00 Delta – Embu: R$ 3,00 Centro – Embu: R$ 3,00 Areias – Brejo: R$ 4,00 Centro – Delta: R$ 1,00 Areias – Delta: R$ 2,00

Qual o menor valor total em passagens para ir de ônibus de Embu para Brejo?
""",
"alternativas": """
A) R$ 5,00
B) R$ 7,00
C) R$ 9,00
D) R$ 13,00
E) R$ 14,00
""",
"gabarito": "C"
}
Q53["enunciado_e_alternativas"] = Q53["enunciado"] + "\n\n" + Q53["alternativas"]

Q54 = {
"enunciado": """
Uma nova modalidade de corrida de carros foi inaugurada, chamada de Fórmula R, para carros autônomos (carros sem motorista, dirigidos por robótica). Na primeira corrida participaram cinco carros, identiﬁcados por números, que iniciaram a corrida na seguinte ordem: 22 (primeiro colocado nos treinos), 16, 27, 31 e 13 (último colocado nos treinos). Uma ultrapassagem ocorre quando um carro passa na frente de um outro carro.

A seguinte ordem de ultrapassagens ocorreu durante a primeira corrida: o carro 27 ultrapassou o carro 16; o carro 13 ultrapassou o carro 31; o carro 16 ultrapassou o carro 27; o carro 16 ultrapassou o carro 22; o carro 27 ultrapassou o carro 22, e então a corrida terminou. Apenas essas ultrapassagens aconteceram. Qual a ordem de chegada dos carros, do primeiro ao último colocado?
""",
"alternativas": """
A) 27, 16, 22, 13, 31
B) 22, 27, 16, 31, 13
C) 22, 16, 27, 31, 13
D) 16, 22, 27, 13, 31
E) 16, 27, 22, 13, 31
""",
"gabarito": "E"
}
Q54["enunciado_e_alternativas"] = Q54["enunciado"] + "\n\n" + Q54["alternativas"]

Q55 = {
"enunciado": """
Uma família decidiu fazer um jantar especial comemorando a medalha da OBI que os irmãos João e Maria ganharam na OBI. Estarão presentes João, Maria, pai, mãe, tio e tia. A mesa de jantar é redonda e tem lugar para exatamente seis pessoas, em seis cadeiras ao redor da mesa. O arranjo dos lugares das pessoas à mesa obedece às seguintes restrições: • João não pode ocupar uma cadeira vizinha à cadeira do tio. • A tia não pode ocupar uma cadeira vizinha à cadeira da mãe. • Maria deve ocupar uma cadeira vizinha à cadeira da mãe.

Qual das seguintes alternativas é um possível arranjo da família ao redor da mesa?
""",
"alternativas": """
A) mãe, tia, Maria, tio, João, pai
B) mãe, tia, tio, João, Maria, pai
C) tio, pai, João, tia, mãe, Maria
D) tio, Maria, mãe, João, tia, pai
E) tio, tia, Maria, mãe, pai, João
""",
"gabarito": "D"
}
Q55["enunciado_e_alternativas"] = Q55["enunciado"] + "\n\n" + Q55["alternativas"]

Q56 = {
"enunciado": """
A professora de Ciências vai levar a turma para uma visita ao Parque Ecológico e a Diretora quer preparar uma merenda especial para os alunos levarem no dia da visita. Haverá exatamente três tipos diferentes de merendas. Cada tipo de merenda será composto por exatamente três variedades de frutas, entre seis variedades de frutas: banana, caju, ﬁgo, maçã, pêra e uva. As seguintes condições devem ser obedecidas: • Cada variedade de fruta será incluída em ao menos um tipo de merenda. • Exatamente uma variedade de fruta será incluída em todos os tipos de merenda. • Pêra não é incluída no mesmo tipo de merenda em que uva é incluída. • Se banana é incluída em um tipo de merenda, então maçã não é incluída nesse tipo de merenda.

Qual das seguintes alternativas poderia ser verdadeira?
""",
"alternativas": """
A) Uva está presente em todas as merendas que contêm caju e em todas as merendas que contêm ﬁgo.
B) Caju está presente em todas as merendas que contêm ﬁgo, e ﬁgo está presente em todas as merendas que contêm caju.
C) Figo está presente em todas as merendas que contêm maçã e em todas as merendas que contêm caju.
D) Todas as merendas contêm uva.
E) Todas as merendas contêm banana.
""",
"gabarito": "C"
}
Q56["enunciado_e_alternativas"] = Q56["enunciado"] + "\n\n" + Q56["alternativas"]

Q57 = {
"enunciado": """
Uma empresa de refrigerantes fez uma pesquisa na internet para escolher o nome de seu novo refrigerante. Os internautas votaram em cinco nomes: Kola, Metro, Pong, Samba e Zip . Sabe-se o seguinte sobre o resultado: • Samba teve mais votos do que Pong. • Samba teve mais votos do que Kola mas menos votos do que Zip. • Metro teve menos votos do que Kola.

Qual foi o nome mais votado na pesquisa?
""",
"alternativas": """
A) Kola
B) Metro
C) Zip
D) Samba
E) Pong
""",
"gabarito": "C"
}
Q57["enunciado_e_alternativas"] = Q57["enunciado"] + "\n\n" + Q57["alternativas"]

Q58 = {
"enunciado": """
Um palíndromo é um número inteiro positivo, sem zeros à esquerda, que é o mesmo se lido da esquerda para a direita ou da direita para a esquerda. Por exemplo, os números 11 e 65256 são palíndromos, mas os números 010 e 123 não são.

Qual das alternativas abaixo não é palíndromo?
""",
"alternativas": """
A) 8989898
B) 527725
C) 4853854
D) 1110111
E) 9876789
""",
"gabarito": "C"
}
Q58["enunciado_e_alternativas"] = Q58["enunciado"] + "\n\n" + Q58["alternativas"]

Q59 = {
"enunciado": """
Uma ilha tem exatamente seis cidades, chamadas Lagoa, Matão, Nazaré, Olaria, Porto e Queimada. Existem exatamente seis estradas ligando as cidades: Lagoa – Matão Olaria – Porto Nazaré – Olaria Olaria – Matão Matão – Porto Queimada – Nazaré Há exatamente um pedágio em cada estrada, com valor de R$ 2,00. Na estrada Olaria – Matão há uma ponte em que é proibido passar caminhões com peso acima de 15 toneladas. Na estrada Olaria – Porto há uma ponte em que é proibido passar caminhões com peso acima de 20 toneladas.

Qual o menor valor a ser pago em pedágios para um caminhão com peso de 18 toneladas sair de Lagoa e chegar até Queimada?
""",
"alternativas": """
A) R$ 5,00
B) R$ 6,00
C) R$ 8,00
D) R$ 9,00
E) R$ 10,00
""",
"gabarito": "E"
}
Q59["enunciado_e_alternativas"] = Q59["enunciado"] + "\n\n" + Q59["alternativas"]

Q60 = {
"enunciado": """
Cinco amigos músicos: Ana, Chico, Diva, Eva e Luiz, resolveram gravar uma música para divulgar na Internet. Cada amigo vai tocar um dos seguintes instrumentos: Bateria, Flauta, Guitarra, Piano e Viola. Algumas restrições devem ser obedecidas para deﬁnir qual instrumento cada amigo vai tocar: • Ana só toca Flauta ou Viola. • Diva toca somente Guitarra ou Flauta. • Eva não toca Guitarra. • Luiz toca qualquer instrumento, mas se Chico tocar Bateria, Luiz vai tocar Flauta.

Qual das opções abaixo é uma atribuição válida de instrumentos?
""",
"alternativas": """
A) Bateria: Ana, Flauta: Eva, Guitarra: Luiz, Piano: Diva, Viola: Chico.
B) Bateria: Chico, Flauta: Luiz, Guitarra: Ana, Piano: Diva, Viola: Eva
C) Bateria: Luiz, Flauta: Ana, Guitarra: Diva, Piano: Chico, Viola: Eva.
D) Bateria: Chico, Flauta: Luiz, Guitarra: Diva, Piano: Ana, Viola: Eva
E) Bateria: Chico, Flauta: Diva, Guitarra: Ana, Piano: Eva, Viola: Luiz
""",
"gabarito": "C"
}
Q60["enunciado_e_alternativas"] = Q60["enunciado"] + "\n\n" + Q60["alternativas"]

Q61 = {
"enunciado": """
Numa epidemia por um novo tipo de vírus, uma das tarefas mais importantes dos médicos infectologistas é determinar quem foi o Paciente Zero, ou seja, a pessoa que foi infectada primeiro pelo novo vírus. O Paciente Zero geralmente é infectado por um animal (morcego, por exemplo). Dizemos que a pessoa X foi infectada diretamente pela pessoa Y quando X teve contato com Y. Dizemos que X foi infectada indiretamente por Y quando X não teve contato com Y, mas teve contato com uma pessoa que Y infectou, direta ou indiretamente. Numa recente epidemia no reino da Nlogônia, os médicos determinaram que: • Duda infectou diretamente Neco e Sula • Elba foi infectada diretamente por Neco • Teco infectou diretamente Zico e Duda • Bia foi infectada diretamente por Duda • Neco infectou diretamente Mano

Qual das alternativas seguintes é a pessoa que foi o Paciente Zero?
""",
"alternativas": """
A) Duda
B) Elba
C) Teco
D) Zico
E) Neco
""",
"gabarito": "C"
}
Q61["enunciado_e_alternativas"] = Q61["enunciado"] + "\n\n" + Q61["alternativas"]

Q62 = {
"enunciado": """
O rei na Nlgônia decidiu povoar uma ilha inabitada do reino, construindo na ilha cinco novas cidades. O rei quer construir estradas entre as cinco cidades. Duas cidades são consideradas desconectadas se não houver caminho formado por estradas entre elas. Por exemplo, se houver uma estrada ligando a cidade A à cidade B e outra estrada ligando a cidade B à cidade C, então a cidade A está conectada à cidade C, pois é possível ir de A para C passando pela cidade B. O rei tem o seguinte plano: enquanto houver um par de cidades desconectadas, serão sorteadas duas cidades da ilha; se já não houver uma estrada entre as duas cidades sorteadas, uma nova estrada será construída entre essas duas cidades.

Qual é o número mínimo de estradas que podem ser construídas seguindo o plano do rei?
""",
"alternativas": """
A) 3
B) 4
C) 5
D) 8
E) 10
""",
"gabarito": "B"
}
Q62["enunciado_e_alternativas"] = Q62["enunciado"] + "\n\n" + Q62["alternativas"]

Q63 = {
"enunciado": """
Dona Minhoca construiu quatro túneis – Q, R, S e T – embaixo da terra, ligando os quadro cômodos – A, B, C e D – da sua residência. Cada tunel tem exatamente o mesmo comprimento e conecta exatamente dois cômodos diferentes, da seguinte forma: • Q conecta A e C • R conecta B e C • S conecta A e B • T conecta B e D

Qual das seguintes alternativas é uma ordem correta de cômodos num passeio em que Dona Minhoca visita todos os cômodos de sua residência, partindo do cômodo A, usando apenas os túneis e nunca usando um túnel mais de uma vez?
""",
"alternativas": """
A) A, B, C, D
B) A, C, B, D
C) A, C, D, B
D) A, D, B, C
E) A, D, C, B
""",
"gabarito": "B"
}
Q63["enunciado_e_alternativas"] = Q63["enunciado"] + "\n\n" + Q63["alternativas"]

Q64 = {
"enunciado": """
Show de Talentos Seis estudantes, Pipa, Quico, Rui, Sara, Teco e Ula, vão se apresentar no Show de Talentos organizado pelo Grêmio de Estudantes. No show, cada estudante vai se apresentar sozinho no palco, um em seguida do outro. Nenhum estudante vai se apresentar mais do que uma vez, e nenhum outro estudante além dos seis vai se apresentar no Show de Talentos. As seguintes condições devem ser obedecidas: • Pipa, Quico e Rui devem se apresentar um imediatamente em seguida do outro, em alguma ordem (por exemplo, a ordem pode ser Pipa, Quico, Rui ou Quico, Rui, Pipa). • Teco e Ula devem se apresentar antes do que Rui. • Sara deve ser ou a primeira ou a última a se apresentar. • Exatamente um estudante deve se apresentar entre Pipa e Ula, independentemente de Pipa se apresentar antes ou após Ula.

Qual das alternativas abaixo é uma ordem correta em que os estudantes poderiam se apresentar?
""",
"alternativas": """
A) Sara, Teco, Ula, Rui, Pipa, Quico
B) Sara, Pipa, Quico, Rui, Teco, Ula
C) Teco, Sara, Pipa, Rui, Quico, Ula
D) Ula, Rui, Teco, Quico, Pipa, Sara
E) Teco, Pipa, Quico, Ula, Rui, Sara
""",
"gabarito": "A"
}
Q64["enunciado_e_alternativas"] = Q64["enunciado"] + "\n\n" + Q64["alternativas"]

Q65 = {
"enunciado": """
O time de futsal da escola, formado por Adão, Beto, Caio, Deco e Edu, foi campeão no Torneio da Cidade e o técnico levou os jogadores para comemorar numa pizzaria. Os cinco jogadores sentam-se ao redor de uma mesa redonda, que acomoda exatamente cinco pessoas. Adão e Edu sentam-se um ao lado do outro. Beto e Caio não se sentam um ao lado do outro.

Os dois jogadores sentados ao lado de Beto são:
""",
"alternativas": """
A) Adão e Deco
B) Adão e Caio
C) Caio e Edu
D) Caio e Deco
E) Adão e Edu
""",
"gabarito": "A"
}
Q65["enunciado_e_alternativas"] = Q65["enunciado"] + "\n\n" + Q65["alternativas"]

Q66 = {
"enunciado": """
Vô João guardou suas medalhas em Olimpíadas, ganhas quando era jovem, num cofre com senha eletrônica. O cofre somente pode ser aberto com uma senha de nove dígitos. Vô João quer abrir o cofre para mostrar as medalhas para sua netinha, mas não se lembra da senha. Ele se lembra, entretanto, de alguns fatos sobre a senha: • Os únicos dígitos usados na senha são 4, 5, 6 e 7. • O dígito com o maior valor é o dígito usado menos vezes na senha. • O dígito com o menor valor é o dígito usado mais vezes na senha. • A senha é a mesma se lida da direita para a esquerda ou da esquerda para a direita. • Dígitos vizinhos na senha são diferentes. • O dígito mais à direita é ímpar.

Qual das alternativas abaixo é a senha do cofre de Vô João?
""",
"alternativas": """
A) 5 4 4 6 7 6 4 4 5
B) 4 6 4 5 7 4 6 4 5
C) 5 4 6 4 7 4 6 4 5
D) 4 6 7 4 5 4 7 6 4
E) 7 4 5 4 6 4 5 4 7
""",
"gabarito": "C"
}
Q66["enunciado_e_alternativas"] = Q66["enunciado"] + "\n\n" + Q66["alternativas"]

Q67 = {
"enunciado": """
No torneio de Roland Garros, um dos mais tradicionais torneios de tênis do mundo, realizado em Paris, participam 128 tenistas. Em cada partida participam dois jogadores, sendo que o vencedor passa para a próxima fase e o perdedor é eliminado do torneio. A cada rodada, os tenistas que ainda continuam no torneio participam de exatamente uma partida.

Qual o número total de partidas desse torneio?
""",
"alternativas": """
A) 32
B) 64
C) 65
D) 127
E) 128
""",
"gabarito": "D"
}
Q67["enunciado_e_alternativas"] = Q67["enunciado"] + "\n\n" + Q67["alternativas"]

Q68 = {
"enunciado": """
As amigas Alice, Bia, Clara, Duda, Elza, Iza, e Lia são amigas inseparáveis. Estão sempre juntas e adoram fazer esportes, ler, cozinhar, jogar no computador... Agora estão aprendendo a programar computadores para desenvolverem seus próprios jogos. Mas nada disso interessa para esta tarefa: estamos interessados apenas nas suas idades. Sabemos que cada amiga nasceu em uma data diferente e que: • Alice nasceu antes do que Duda. • Alice nasceu depois do que Iza e depois do que Lia. • Bia nasceu depois do que Lia. • Lia nasceu depois do que Clara. • Clara nasceu depois do que Elza. • Iza não é a mais velha.

Qual das seguintes alternativas poderia ser uma lista ordenada das amigas, da mais jovem para a mais velha?
""",
"alternativas": """
A) Bia, Duda, Alice, Iza, Clara, Lia, Elza
B) Bia, Duda, Alice, Lia, Clara, Elza, Iza
C) Duda, Alice, Bia, Iza, Lia, Clara, Elza
D) Duda, Alice, Iza, Lia, Bia, Clara, Elza
E) Alice, Duda, Bia, Lia, Iza, Clara, Elza
""",
"gabarito": "C"
}
Q68["enunciado_e_alternativas"] = Q68["enunciado"] + "\n\n" + Q68["alternativas"]

Q69 = {
"enunciado": """
Um problema clássico em computação é denominado mais longa subsequência crescente. Esse problema consiste em, dada uma sequência S de números, encontrar uma subsequência R tal que • R é obtida removendo alguns elementos de S, sem alterar a ordem dos elementos não removidos. • Os números de R estão ordenados do menor para o maior. • R tem o maior número de elementos possível. Por exemplo, para a sequência de sete elementos S = {7, 4, 1, 5, 6, 2, 3}, uma possível mais longa subsequência crescente é R = {1, 2, 3}, com três elementos (note que esta não a única possível mais longa subsequência crescente de S).

Para qual das sequências a seguir a maior subsequência máxima tem exatamente dois elementos?
""",
"alternativas": """
A) {1, 2, 3, 4, 5}
B) {5, 2, 3, 4, 1}
C) {5, 2, 3, 1, 4}
D) {5, 3, 4, 2, 1}
E) {5, 4, 3, 2, 1}
""",
"gabarito": "D"
}
Q69["enunciado_e_alternativas"] = Q69["enunciado"] + "\n\n" + Q69["alternativas"]

Q70 = {
"enunciado": """
Um pasteleiro vai fritar três pastéis, um de cada vez, sendo que cada pastel terá como recheio exatamente dois ingredientes entre azeitona, bacon, carne, palmito, queijo e tomate. Nenhum ingrediente será usado em mais de um pastel. Os recheios devem obedecer às seguintes condições: • Azeitona não pode ser usada junto com palmito. • Queijo e tomate devem ser usados no mesmo pastel. • Carne deve ser usada no segundo pastel se queijo é usado no primeiro. • Palmito deve ser usado em algum pastel frito após o pastel com carne.

Qual das seguintes alternativas é uma ordem correta dos pastéis que são fritos, do primeiro ao terceiro?
""",
"alternativas": """
A) Carne e azeitona; queijo e tomate; palmito e bacon
B) Carne e bacon; queijo e tomate; azeitona e palmito
C) Queijo e tomate; carne e palmito; bacon e azeitona
D) Carne e tomate; palmito e azeitona; queijo e bacon
E) Palmito e bacon; queijo e tomate; azeitona e carne
""",
"gabarito": "A"
}
Q70["enunciado_e_alternativas"] = Q70["enunciado"] + "\n\n" + Q70["alternativas"]

Q71 = {
"enunciado": """
Uma equipe de seis corredores vai participar de uma corrida de revezamento. Os corredores são Lia, Maria, Nalvo, Olga, Pietra e Queiroz. A corrida tem seis trechos e cada corredor vai correr exatamente um trecho da corrida. A ordem em que os corredores participam obedece às seguintes condições: • Maria deve ser a primeira ou a última corredora. • Deve haver exatamente um corredor ou corredora entre Nalvo e Queiroz. • Nalvo deve correr após Lia mas antes de Queiroz.

Qual das seguintes alternativas é uma ordem correta para os corredores participarem da corrida, do primeiro ao último trecho?
""",
"alternativas": """
A) Lia, Maria, Nalvo, Olga, Queiroz, Pietra
B) Lia, Nalvo, Queiroz, Pietra, Olga, Maria
C) Maria, Nalvo, Lia, Queiroz, Olga, Pietra
D) Maria, Lia, Olga, Nalvo, Pietra, Queiroz
E) Lia, Queiroz, Pietra, Nalvo, Olga, Maria
""",
"gabarito": "D"
}
Q71["enunciado_e_alternativas"] = Q71["enunciado"] + "\n\n" + Q71["alternativas"]

Q72 = {
"enunciado": """
Beliches são camas duplas com uma cama em cima e uma cama em baixo. Quatro amigas – Joana, Keila, Leda, Meire – estão viajando e alugaram um quarto com dois beliches, um pintado de azul e um pintado de verde. Joana quer dormir na cama de cima, Leda não quer dormir no beliche verde e Keila não quer dormir no mesmo beliche que Meire.

Qual das seguintes alternativas é uma lista correta das camas em que as amigas dormem?
""",
"alternativas": """
A) Azul: Leda (baixo) e Keila (cima) Verde: Meire (baixo) e Joana (cima)
B) Azul: Leda (baixo) e Joana (cima) Verde: Meire (baixo) e Keila (cima)
C) Azul: Leda (baixo) e Keila (cima) Verde: Joana (baixo) e Meire (cima)
D) Azul: Keila (baixo) e Joana (cima) Verde: Meire (baixo) e Leda (cima)
E) Azul: Keila (baixo) e Meire (cima) Verde: Leda (baixo) e Joana (cima)
""",
"gabarito": "A"
}
Q72["enunciado_e_alternativas"] = Q72["enunciado"] + "\n\n" + Q72["alternativas"]

Q73 = {
"enunciado": """
O Centro Acadêmico decidiu organizar um torneio de xadrez com os oito melhores jogadores da escola, e conseguiu patrocínio da pizzaria do bairro. Inicialmente cada jogador ganha um vale-pizza. Os jogadores decidem entre si a ordem dos jogos e quem joga contra quem. Ao final de cada partida, o vencedor ganha todos os vales-pizza do adversário, e mais dois novos vales-pizza. O jogador que perde é eliminado do torneio. O torneio continua até restar apenas um jogador, que é o campeão (ou a campeã) do torneio.

Qual o número total de vales-pizza que o campeão (ou a campeã) do torneio ganha?
""",
"alternativas": """
A) 10
B) 14
C) 16
D) 20
E) 22
""",
"gabarito": "E"
}
Q73["enunciado_e_alternativas"] = Q73["enunciado"] + "\n\n" + Q73["alternativas"]

Q74 = {
"enunciado": """
Senhor Toupeira construiu quatro túneis – X, Y, T e Z – embaixo da terra, ligando os quatro cômodos – sala, quarto, cozinha e banheiro – da sua residência. Cada tunel tem exatamente o mesmo comprimento e conecta exatamente dois cômodos diferentes, da seguinte forma: • Y conecta quarto e cozinha • T conecta quarto e banheiro • X conecta cozinha e banheiro • Z conecta quarto e sala

Se num passeio pelos cômodos Senhor Toupeira percorre o comprimento inteiro de cada túnel exatamente uma vez, qual seguintes alternativas é uma lista completa dos cômodos que ele visita duas vezes?
""",
"alternativas": """
A) quarto
B) quarto, cozinha
C) quarto, banheiro
D) sala, quarto
E) quarto, cozinha, banheiro
""",
"gabarito": "A"
}
Q74["enunciado_e_alternativas"] = Q74["enunciado"] + "\n\n" + Q74["alternativas"]

Q75 = {
"enunciado": """
Em uma corrida participaram cinco carros, identificados por letras, que iniciaram a corrida na ordem J (primeira posição), K, L, M e N (última posição). Uma ultrapassagem ocorre quando um carro passa na frente de um outro carro. Durante a corrida, cada carro fez exatamente uma ultrapassagem e em nenhum momento o primeiro colocado ultrapassa o último colocado (como a pista é circular isso poderia ocorrer, mas é garantido que não ocorreu).

Se o carro J não ultrapassou o carro K, qual a melhor posição e a pior posição que o carro J pode ter chegado ao final da corrida?
""",
"alternativas": """
A) melhor: primeira; pior: segunda
B) melhor: primeira; pior: quarta
C) melhor: segunda; pior: terceira
D) melhor: segunda; pior: quarta
E) melhor: segunda; pior: quinta
""",
"gabarito": "D"
}
Q75["enunciado_e_alternativas"] = Q75["enunciado"] + "\n\n" + Q75["alternativas"]

Q76 = {
"enunciado": """
A Agência Espacial Brasileira vai lançar cinco satélites para monitorar a região amazônica. Os satélites têm nomes de afluentes do Rio Amazonas: Coari, Içá, Juruá, Purus e Tefé. As seguintes condições serão obedecidas para a ordem dos lançamentos: • Os satélites Tefé e Purus serão lançados um imediatamente após o outro, em alguma ordem (ou seja, primeiro Tefé ou primeiro Purus). • Exatamente um satélite será lançado após Coari, mas antes de Tefé ser lançado (ou seja, exatamente um satélite é lançado entre Coari e Tefé). • Içá é o primeiro, o terceiro ou o quinto satélite lançado.

Qual das seguintes alternativas é uma possível ordem de lançamento, do primeiro para o último?
""",
"alternativas": """
A) Juruá, Coari, Içá, Tefé, Purus
B) Içá, Juruá, Coari, Tefé, Purus
C) Tefé, Coari, Içá, Juruá, Purus
D) Purus, Tefé, Içá, Coari, Juruá
E) Juruá, Içá, Coari, Tefé, Purus
""",
"gabarito": "A"
}
Q76["enunciado_e_alternativas"] = Q76["enunciado"] + "\n\n" + Q76["alternativas"]

Q77 = {
"enunciado": """
A professora Meire encontrou três casacos esquecidos por alunos na sala de aulas: um casaco roxo, um casaco azul e um casaco verde. Ela se recorda que apenas João, Laura e Pedro vieram de casaco à escola, e que: • o casaco de Laura não é roxo nem azul; • o casaco de João é azul.

Qual das alternativas abaixo é a lista correta de casacos esquecidos e seus respectivos donos?
""",
"alternativas": """
A) João: azul, Laura: verde, Pedro: roxo
B) João: azul, Laura: roxo, Pedro: verde
C) João: roxo, Laura: azul, Pedro: verde
D) João: roxo, Laura: verde, Pedro: azul
E) João: verde, Laura: roxo, Pedro: azul
""",
"gabarito": "A"
}
Q77["enunciado_e_alternativas"] = Q77["enunciado"] + "\n\n" + Q77["alternativas"]

Q78 = {
"enunciado": """
Um aprendiz de feiticeiro precisa guardar os frascos de poções que ficaram sobre as bancadas após a aula de laboratório. São 100 frascos amarelos, 100 frascos azuis, 100 frascos verdes, 100 frascos vermelhos e 100 frascos roxos. Ele deve guardar os frascos em prateleiras usando a seguinte sequência, repetidamente: amarelo, azul, verde, vermelho e roxo.

Se ele descansa para tomar um chá depois de colocar 8 frascos na prateleira, qual a cor do próximo frasco que ele vai guardar, após o chá?
""",
"alternativas": """
A) amarelo
B) azul
C) verde
D) vermelho
E) roxo
""",
"gabarito": "D"
}
Q78["enunciado_e_alternativas"] = Q78["enunciado"] + "\n\n" + Q78["alternativas"]

Q79 = {
"enunciado": """
O pirata João Malvado finalmente encontrou o tesouro que seu bisavô havia escondido. Mas o tesouro está num cofre com um cadeado que tem uma senha de três dígitos, e o seu bisavô deixou apenas um papel com as seguintes instruções para determinar a senha: • 2 3 1 Exatamente um número está correto e ele está na posição correta. • 3 4 5 Exatamente um número está correto mas ele não está na posição correta. • 4 7 3 Nada está correto. • 2 8 6 Exatamente um número está correto mas ele não está na posição correta. • 1 5 2 Exatamente dois números estão corretos mas ambos não estão nas posições corretas.

Qual a senha correta?
""",
"alternativas": """
A) 3 4 2007
B) 8 4 2005
C) 5 6 2008
D) 5 6 2001
E) 6 5 2001
""",
"gabarito": "D"
}
Q79["enunciado_e_alternativas"] = Q79["enunciado"] + "\n\n" + Q79["alternativas"]

Q80 = {
"enunciado": """
Vamos chamar de tríade um número inteiro que • é composto por exatamente três dígitos; • contém apenas dígitos de 1 a 9 (zero não faz parte de tríades); • os dígitos são sequenciais, em ordem crescente. Por exemplo, 123 e 567 são tríades, mas 432, 568, 012 e 888 não são tríades.

Quantas tríades são números pares?
""",
"alternativas": """
A) 1
B) 2
C) 3
D) 4
E) 5
""",
"gabarito": "C"
}
Q80["enunciado_e_alternativas"] = Q80["enunciado"] + "\n\n" + Q80["alternativas"]

from pathlib import Path

from openpyxl import Workbook, load_workbook

QUESTOES_NOMEADAS = [
	(nome, valor) for nome, valor in globals().items()
	if nome.startswith("Q") and nome[1:].isdigit()
]
QUESTOES = [valor for _, valor in QUESTOES_NOMEADAS]


def salvar_planilha_enunciados(base_dir="."):
	caminho = Path(base_dir) / "questoes_enunciado_e_alternativas.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Enunciado e alternativas"
	aba.append(["Questão", "Enunciado", "Alternativas", "Gabarito"])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([
			numero,
			questao["enunciado"].strip(),
			questao["alternativas"].strip(),
			questao["gabarito"],
		])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B", "C", "D"]:
		aba.column_dimensions[coluna].width = 25
	aba.column_dimensions["B"].width = 80
	aba.column_dimensions["C"].width = 60
	planilha.save(caminho)
	return caminho


def salvar_planilha_veredito(base_dir="."):
	caminho = Path(base_dir) / "veredito.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Veredito"
	aba.append([
		"Questão",
		"Gabarito oficial",
		"Gabarito do agente",
		"Confere com o oficial",
		"Nenhuma alternativa correta",
	])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([numero, questao["gabarito"], None, None, None])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B", "C", "D", "E"]:
		aba.column_dimensions[coluna].width = 20
	planilha.save(caminho)
	return caminho


def atualizar_planilha_veredito(
	id_questao: str,
	gabarito_oficial: str,
	gabarito_agente: str,
	nenhuma_alternativa_correta: bool,
	confere_gabarito: bool,
	base_dir=".",
):
	"""Registra a resposta independente sem alterar o gabarito oficial."""
	caminho = Path(base_dir) / "veredito.xlsx"
	if not caminho.exists():
		salvar_planilha_veredito(base_dir)

	planilha = load_workbook(caminho)
	aba = planilha["Veredito"]
	cabecalhos = {
		str(celula.value).strip(): celula.column
		for celula in aba[1]
		if celula.value is not None
	}

	coluna_questao = cabecalhos.get("Questão")
	if coluna_questao is None:
		raise ValueError(f"A planilha '{caminho}' não contém a coluna 'Questão'.")

	coluna_oficial = cabecalhos.get("Gabarito oficial", cabecalhos.get("Veredito"))
	if coluna_oficial is None:
		raise ValueError(
			f"A planilha '{caminho}' não contém a coluna do gabarito oficial."
		)
	aba.cell(row=1, column=coluna_oficial).value = "Gabarito oficial"

	coluna_agente = cabecalhos.get("Gabarito do agente")
	if coluna_agente is None:
		coluna_agente = aba.max_column + 1
		aba.cell(row=1, column=coluna_agente).value = "Gabarito do agente"

	coluna_conferencia = cabecalhos.get("Confere com o oficial")
	if coluna_conferencia is None:
		coluna_conferencia = aba.max_column + 1
		aba.cell(row=1, column=coluna_conferencia).value = "Confere com o oficial"

	coluna_sem_gabarito = cabecalhos.get("Nenhuma alternativa correta")
	if coluna_sem_gabarito is None:
		coluna_sem_gabarito = aba.max_column + 1
		aba.cell(row=1, column=coluna_sem_gabarito).value = (
			"Nenhuma alternativa correta"
		)

	numero_questao = int(id_questao[1:])
	for linha in range(2, aba.max_row + 1):
		valor = aba.cell(row=linha, column=coluna_questao).value
		if str(valor).strip().upper() in {str(numero_questao), id_questao.upper()}:
			aba.cell(row=linha, column=coluna_oficial).value = gabarito_oficial
			aba.cell(row=linha, column=coluna_agente).value = gabarito_agente
			aba.cell(row=linha, column=coluna_sem_gabarito).value = (
				"Sim" if nenhuma_alternativa_correta else "Não"
			)
			aba.cell(row=linha, column=coluna_conferencia).value = (
				"Sim" if confere_gabarito else "Não"
			)
			break
	else:
		linha = aba.max_row + 1
		aba.cell(row=linha, column=coluna_questao).value = numero_questao
		aba.cell(row=linha, column=coluna_oficial).value = gabarito_oficial
		aba.cell(row=linha, column=coluna_agente).value = gabarito_agente
		aba.cell(row=linha, column=coluna_sem_gabarito).value = (
			"Sim" if nenhuma_alternativa_correta else "Não"
		)
		aba.cell(row=linha, column=coluna_conferencia).value = (
			"Sim" if confere_gabarito else "Não"
		)

	for coluna in (
		coluna_questao,
		coluna_oficial,
		coluna_agente,
		coluna_sem_gabarito,
		coluna_conferencia,
	):
		aba.column_dimensions[aba.cell(row=1, column=coluna).column_letter].width = 24
	planilha.save(caminho)
	return caminho


def salvar_planilhas(base_dir="."):
	caminho_enunciados = salvar_planilha_enunciados(base_dir)
	caminho_veredito = salvar_planilha_veredito(base_dir)
	return caminho_enunciados, caminho_veredito


if __name__ == "__main__":
	salvar_planilhas()
from pathlib import Path

from openpyxl import Workbook

QUESTOES_NOMEADAS = [
	(nome, valor) for nome, valor in globals().items()
	if nome.startswith("Q") and nome[1:].isdigit()
]
QUESTOES = [valor for _, valor in QUESTOES_NOMEADAS]


def salvar_planilha_enunciados(base_dir="."):
	caminho = Path(base_dir) / "questoes_enunciado_e_alternativas.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Enunciado e alternativas"
	aba.append(["Questão", "Enunciado", "Alternativas", "Gabarito"])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([
			numero,
			questao["enunciado"].strip(),
			questao["alternativas"].strip(),
			questao["gabarito"],
		])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B", "C", "D"]:
		aba.column_dimensions[coluna].width = 25
	aba.column_dimensions["B"].width = 80
	aba.column_dimensions["C"].width = 60
	planilha.save(caminho)
	return caminho


def salvar_planilha_veredito(base_dir="."):
	caminho = Path(base_dir) / "veredito.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Veredito"
	aba.append(["Questão", "Veredito"])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([numero, questao["gabarito"]])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B"]:
		aba.column_dimensions[coluna].width = 20
	planilha.save(caminho)
	return caminho


def salvar_planilhas(base_dir="."):
	caminho_enunciados = salvar_planilha_enunciados(base_dir)
	caminho_veredito = salvar_planilha_veredito(base_dir)
	return caminho_enunciados, caminho_veredito


if __name__ == "__main__":
	salvar_planilhas()
from pathlib import Path

from openpyxl import Workbook, load_workbook

QUESTOES_NOMEADAS = [
	(nome, valor) for nome, valor in globals().items()
	if nome.startswith("Q") and nome[1:].isdigit()
]
QUESTOES = [valor for _, valor in QUESTOES_NOMEADAS]


def salvar_planilha_enunciados(base_dir="."):
	caminho = Path(base_dir) / "questoes_enunciado_e_alternativas.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Enunciado e alternativas"
	aba.append(["Questão", "Enunciado", "Alternativas", "Gabarito"])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([
			numero,
			questao["enunciado"].strip(),
			questao["alternativas"].strip(),
			questao["gabarito"],
		])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B", "C", "D"]:
		aba.column_dimensions[coluna].width = 25
	aba.column_dimensions["B"].width = 80
	aba.column_dimensions["C"].width = 60
	planilha.save(caminho)
	return caminho


def salvar_planilha_veredito(base_dir="."):
	caminho = Path(base_dir) / "veredito.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Veredito"
	aba.append([
		"Questão",
		"Gabarito oficial",
		"Gabarito do agente",
		"Confere com o oficial",
		"Nenhuma alternativa correta",
	])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([numero, questao["gabarito"], None, None, None])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B", "C", "D", "E"]:
		aba.column_dimensions[coluna].width = 20
	planilha.save(caminho)
	return caminho


def atualizar_planilha_veredito(
	id_questao: str,
	gabarito_oficial: str,
	gabarito_agente: str,
	nenhuma_alternativa_correta: bool,
	confere_gabarito: bool,
	base_dir=".",
):
	"""Registra a resposta independente sem alterar o gabarito oficial."""
	caminho = Path(base_dir) / "veredito.xlsx"
	if not caminho.exists():
		salvar_planilha_veredito(base_dir)

	planilha = load_workbook(caminho)
	aba = planilha["Veredito"]
	cabecalhos = {
		str(celula.value).strip(): celula.column
		for celula in aba[1]
		if celula.value is not None
	}

	coluna_questao = cabecalhos.get("Questão")
	if coluna_questao is None:
		raise ValueError(f"A planilha '{caminho}' não contém a coluna 'Questão'.")

	coluna_oficial = cabecalhos.get("Gabarito oficial", cabecalhos.get("Veredito"))
	if coluna_oficial is None:
		raise ValueError(
			f"A planilha '{caminho}' não contém a coluna do gabarito oficial."
		)
	aba.cell(row=1, column=coluna_oficial).value = "Gabarito oficial"

	coluna_agente = cabecalhos.get("Gabarito do agente")
	if coluna_agente is None:
		coluna_agente = aba.max_column + 1
		aba.cell(row=1, column=coluna_agente).value = "Gabarito do agente"

	coluna_conferencia = cabecalhos.get("Confere com o oficial")
	if coluna_conferencia is None:
		coluna_conferencia = aba.max_column + 1
		aba.cell(row=1, column=coluna_conferencia).value = "Confere com o oficial"

	coluna_sem_gabarito = cabecalhos.get("Nenhuma alternativa correta")
	if coluna_sem_gabarito is None:
		coluna_sem_gabarito = aba.max_column + 1
		aba.cell(row=1, column=coluna_sem_gabarito).value = (
			"Nenhuma alternativa correta"
		)

	numero_questao = int(id_questao[1:])
	for linha in range(2, aba.max_row + 1):
		valor = aba.cell(row=linha, column=coluna_questao).value
		if str(valor).strip().upper() in {str(numero_questao), id_questao.upper()}:
			aba.cell(row=linha, column=coluna_oficial).value = gabarito_oficial
			aba.cell(row=linha, column=coluna_agente).value = gabarito_agente
			aba.cell(row=linha, column=coluna_sem_gabarito).value = (
				"Sim" if nenhuma_alternativa_correta else "Não"
			)
			aba.cell(row=linha, column=coluna_conferencia).value = (
				"Sim" if confere_gabarito else "Não"
			)
			break
	else:
		linha = aba.max_row + 1
		aba.cell(row=linha, column=coluna_questao).value = numero_questao
		aba.cell(row=linha, column=coluna_oficial).value = gabarito_oficial
		aba.cell(row=linha, column=coluna_agente).value = gabarito_agente
		aba.cell(row=linha, column=coluna_sem_gabarito).value = (
			"Sim" if nenhuma_alternativa_correta else "Não"
		)
		aba.cell(row=linha, column=coluna_conferencia).value = (
			"Sim" if confere_gabarito else "Não"
		)

	for coluna in (
		coluna_questao,
		coluna_oficial,
		coluna_agente,
		coluna_sem_gabarito,
		coluna_conferencia,
	):
		aba.column_dimensions[aba.cell(row=1, column=coluna).column_letter].width = 24
	planilha.save(caminho)
	return caminho


def salvar_planilhas(base_dir="."):
	caminho_enunciados = salvar_planilha_enunciados(base_dir)
	caminho_veredito = salvar_planilha_veredito(base_dir)
	return caminho_enunciados, caminho_veredito


if __name__ == "__main__":
	salvar_planilhas()
from pathlib import Path

from openpyxl import Workbook

QUESTOES_NOMEADAS = [
	(nome, valor) for nome, valor in globals().items()
	if nome.startswith("Q") and nome[1:].isdigit()
]
QUESTOES = [valor for _, valor in QUESTOES_NOMEADAS]


def salvar_planilha_enunciados(base_dir="."):
	caminho = Path(base_dir) / "questoes_enunciado_e_alternativas.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Enunciado e alternativas"
	aba.append(["Questão", "Enunciado", "Alternativas", "Gabarito"])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([
			numero,
			questao["enunciado"].strip(),
			questao["alternativas"].strip(),
			questao["gabarito"],
		])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B", "C", "D"]:
		aba.column_dimensions[coluna].width = 25
	aba.column_dimensions["B"].width = 80
	aba.column_dimensions["C"].width = 60
	planilha.save(caminho)
	return caminho


def salvar_planilha_veredito(base_dir="."):
	caminho = Path(base_dir) / "veredito.xlsx"
	planilha = Workbook()
	aba = planilha.active
	aba.title = "Veredito"
	aba.append(["Questão", "Veredito"])

	for nome, questao in QUESTOES_NOMEADAS:
		numero = int(nome[1:])
		aba.append([numero, questao["gabarito"]])

	aba.freeze_panes = "A2"
	for coluna in ["A", "B"]:
		aba.column_dimensions[coluna].width = 20
	planilha.save(caminho)
	return caminho


def salvar_planilhas(base_dir="."):
	caminho_enunciados = salvar_planilha_enunciados(base_dir)
	caminho_veredito = salvar_planilha_veredito(base_dir)
	return caminho_enunciados, caminho_veredito


if __name__ == "__main__":
	salvar_planilhas()