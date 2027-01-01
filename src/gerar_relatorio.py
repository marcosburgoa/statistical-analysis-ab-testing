"""Gera reports/relatorio.html: relatório para executivos, arquivo único e offline.

Entrada: reports/data/*.json (produzidos pelos notebooks). Saída: reports/relatorio.html
"""
from __future__ import annotations

import json

from plotly.offline import get_plotlyjs

from src.utils import RAIZ, verificar_privacidade

DADOS = RAIZ / "reports" / "data"


def _ler(nome):
    return json.loads((DADOS / f"{nome}.json").read_text(encoding="utf-8"))


def _pt(x, casas=0):
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _pct(x, casas=1):
    return _pt(x * 100, casas) + "%"


def _pp(x, casas=2):
    return ("+" if x >= 0 else "−") + _pt(abs(x) * 100, casas) + " p.p."


def _rs(x):
    return ("−" if x < 0 else "") + "R$ " + _pt(abs(x))


MODELO = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Teste A/B: a campanha de reativação vale ser lançada?</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--texto:#1d2330;--suave:#5d6677;--linha:#e3e6ec;--azul:#0072B2;--laranja:#E69F00;--vermelho:#D55E00;--verde:#009E73}
@media (prefers-color-scheme: dark){:root{--bg:#12151c;--card:#1b202b;--texto:#e8ebf1;--suave:#a2aab9;--linha:#2b3242}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--texto);font:16px/1.55 "Segoe UI",Arial,sans-serif}
header,main,footer{max-width:1040px;margin:0 auto;padding:0 18px}
header{padding-top:26px}
h1{font-size:1.65rem;line-height:1.2;margin:.3rem 0}
h2{font-size:1.2rem;margin:2.1rem 0 .3rem}
.sub{color:var(--suave);margin:0}
.tag{display:inline-block;font-size:.78rem;padding:2px 12px;border-radius:999px;background:var(--azul);color:#fff}
.aviso{background:#fff4d6;color:#4a3800;border:1px solid #e6c65c;border-radius:10px;padding:10px 14px;margin:1rem 0;font-size:.92rem}
.decisao{background:var(--card);border:1px solid var(--linha);border-left:6px solid var(--laranja);border-radius:12px;padding:16px 18px;margin:1rem 0}
.decisao h2{margin:0 0 .3rem;font-size:1.3rem}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:1rem 0}
.kpi,.card{background:var(--card);border:1px solid var(--linha);border-radius:12px;padding:14px 16px}
.kpi span{display:block;font-size:.82rem;color:var(--suave)}
.kpi strong{display:block;font-size:1.55rem;line-height:1.2;margin-top:2px}
.kpi small{color:var(--suave)}
.grafico{width:100%;height:330px}
table{border-collapse:collapse;width:100%;font-size:.9rem;background:var(--card);border-radius:12px;overflow:hidden}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--linha);vertical-align:top}
th{font-size:.78rem;color:var(--suave);text-transform:uppercase;letter-spacing:.04em}
.nota{font-size:.84rem;color:var(--suave)}
.rolagem{overflow-x:auto}
ul{padding-left:1.2rem}li{margin:.3rem 0}
footer{padding-bottom:40px;color:var(--suave);font-size:.85rem}
@media (max-width:640px){.grafico{height:290px}h1{font-size:1.4rem}}
</style></head>
<body>
<header>
<span class="tag">Teste A/B</span>
<h1>A campanha de reativação vale ser lançada?</h1>
<p class="sub">Cenário com os clientes do grupo Em risco (__ELEG__ clientes). Teste com __NTOT__ clientes, metade recebeu a campanha e metade não.</p>
<div class="aviso"><strong>Dados simulados.</strong> Este é um exercício: os números vêm de uma simulação com premissas declaradas (taxa base de reativação de __TAXA__ e efeito esperado de __EFEITO__), não de clientes reais. O objetivo é mostrar o método que se usaria com dados de verdade.</div>
</header>
<main>

<section class="decisao">
<h2>Decisão: __DECISAO__</h2>
<p>__RESUMO__</p>
</section>

<div class="kpis">
<div class="kpi"><span>Reativação no controle</span><strong>__TC__</strong><small>__XC__ de __NC__ clientes</small></div>
<div class="kpi"><span>Reativação com a campanha</span><strong>__TT__</strong><small>__XT__ de __NT__ clientes</small></div>
<div class="kpi"><span>Diferença</span><strong>__DIF__</strong><small>faixa provável: __IC__</small></div>
<div class="kpi"><span>Receita incremental estimada</span><strong>__RINC__</strong><small>faixa: __RINC_IC__, em 90 dias</small></div>
</div>

<h2>O que testamos e como</h2>
<p>Os clientes do grupo Em risco foram sorteados entre dois grupos do mesmo tamanho. Um recebeu a mensagem de reativação, o outro não. Como o sorteio deixa os grupos parecidos em tudo, a diferença de compras nos 90 dias seguintes pode ser atribuída à campanha.</p>
<ul>
<li><strong>Métrica principal:</strong> % de clientes que voltaram a comprar em 90 dias.</li>
<li><strong>Métrica de proteção:</strong> % de clientes que cancelaram a inscrição nas mensagens (não podemos irritar quem compra).</li>
<li><strong>Tamanho do teste:</strong> __N__ clientes por grupo, calculado para detectar um aumento de 1 ponto percentual em 80% das vezes, aceitando 5% de chance de alarme falso.</li>
<li><strong>Regra de decisão, escrita antes do teste:</strong> lançar só se a faixa provável da diferença ficar toda acima de zero e o cancelamento subir no máximo 0,5 ponto percentual.</li>
</ul>

<h2>Resultado</h2>
<div id="g_dif" class="grafico"></div>
<p class="nota">O ponto é a diferença medida; a barra é a faixa provável (intervalo de confiança de 95%). Se a barra cruza o zero, os dados ainda não excluem que a campanha não faça nada.</p>
<div class="rolagem"><table>
<tr><th>Métrica</th><th>Controle</th><th>Campanha</th><th>Diferença (faixa de 95%)</th><th>Leitura</th></tr>
<tr><td>Reativação em 90 dias</td><td>__TC__</td><td>__TT__</td><td>__DIF__ (__IC__)</td><td>__LEIT1__</td></tr>
<tr><td>Receita por cliente em 90 dias</td><td>__RC__</td><td>__RT__</td><td>__RDIF__ (__RIC__)</td><td>__LEIT2__</td></tr>
<tr><td>Cancelamento de inscrição</td><td>__CC__</td><td>__CT__</td><td>__CDIF__ (__CIC__)</td><td>__LEIT3__</td></tr>
</table></div>
<p class="nota">Valor-p da reativação: __P__. É a chance de ver uma diferença tão grande quanto esta se a campanha não fizesse nada. Abaixo de 5% consideramos o efeito detectado.</p>

<h2>O que acontece se repetirmos este teste?</h2>
<p>Um teste é uma amostra, e amostras variam. Repetimos o experimento completo __SEM__ vezes, com clientes diferentes, aplicando a mesma regra de decisão:</p>
<div id="g_dec" class="grafico"></div>
<p class="nota">Na simulação sabemos que o efeito verdadeiro é de __EFEITO__. Mesmo assim, um teste com 80% de poder chega a “lançar” em cerca de __LANC__ das repetições: o restante é azar de amostra, que só se reduz com mais clientes. Em dados reais não sabemos o efeito verdadeiro, e é por isso que a regra de decisão vem escrita antes.</p>

<h2>Por que confiar no método</h2>
<div class="kpis">
<div class="kpi"><span>Falsos alarmes (campanha sem efeito)</span><strong>__FP__</strong><small>esperado: 5%</small></div>
<div class="kpi"><span>Efeito real detectado</span><strong>__PODER__</strong><small>esperado: 80%</small></div>
<div class="kpi"><span>Intervalos que acertam o efeito verdadeiro</span><strong>__COB__</strong><small>esperado: 95%</small></div>
<div class="kpi"><span>Falsos alarmes se espiar o resultado</span><strong>__ESPIAR__</strong><small>olhando __OLH__ vezes e parando no primeiro “significativo”</small></div>
</div>
<p><strong>Aviso prático:</strong> olhar o resultado todo dia e encerrar o teste quando aparece “significativo” multiplica os alarmes falsos por mais de três. Por isso o tamanho do teste e a regra de parada são fixados antes.</p>
<div id="g_p" class="grafico"></div>
<p class="nota">Valores-p de __REP__ testes em que a campanha não fazia nada: distribuição aproximadamente uniforme, como esperado de um teste bem calibrado.</p>

<h2>Antes de usar os dados reais</h2>
<ul>
<li>Verificar se a divisão entre grupos saiu como planejado (aqui, __SRM__). Um desvio de proporção invalida o teste. Exemplo plantado no notebook 01: com 6% do grupo da campanha perdidos no registro, o alerta dispara.</li>
<li>Medir o custo da campanha e comparar com a receita incremental: este teste mede só receita, não lucro.</li>
<li>O resultado vale para clientes Em risco e para 90 dias. Efeitos de longo prazo e cansaço da mensagem exigem acompanhamento.</li>
<li>Substituir as premissas (taxa base e efeito esperado) por dados do histórico de campanhas da empresa e refazer o cálculo do tamanho do teste (notebook 00).</li>
</ul>
</main>
<footer>Projeto statistical-analysis-ab-testing. Dados simulados com semente fixa. Código, notebooks e especificações no repositório.</footer>
<script>__PLOTLY__</script>
<script>
var D = __DADOS__;
var C = {azul:"#0072B2", laranja:"#E69F00", vermelho:"#D55E00", verde:"#009E73", cinza:"#888"};
var L = {margin:{l:60,r:20,t:20,b:50}, paper_bgcolor:"rgba(0,0,0,0)", plot_bgcolor:"rgba(0,0,0,0)", font:{size:13}};
function lay(o){return Object.assign({}, L, o);}
var r = D.res;
Plotly.newPlot("g_dif", [{x:[r.diferenca*100], y:["Reativação"], mode:"markers", marker:{size:13,color:C.azul},
  error_x:{type:"data", symmetric:false, array:[(r.ic_newcombe[1]-r.diferenca)*100], arrayminus:[(r.diferenca-r.ic_newcombe[0])*100], color:C.azul, thickness:3},
  hovertemplate:"%{x:.2f} p.p.<extra></extra>"}],
  lay({height:230, xaxis:{title:"Diferença na taxa de reativação (pontos percentuais)", zeroline:false},
  shapes:[{type:"line",x0:0,x1:0,y0:-.5,y1:.5,line:{color:C.cinza,dash:"dash"}},{type:"line",x0:D.plano.efeito_minimo*100,x1:D.plano.efeito_minimo*100,y0:-.5,y1:.5,line:{color:C.verde,dash:"dot"}}],
  annotations:[{x:0,y:.5,text:"sem efeito",showarrow:false,yshift:12,font:{size:11}},{x:D.plano.efeito_minimo*100,y:.5,text:"efeito mínimo (+1 p.p.)",showarrow:false,yshift:12,font:{size:11,color:C.verde}}]}),
  {displayModeBar:false, responsive:true});
var nomes = Object.keys(D.val.decisoes), vals = nomes.map(function(k){return D.val.decisoes[k];});
var cores = nomes.map(function(k){return k==="Lançar"?C.verde:(k.indexOf("Inconclusivo")==0?C.laranja:C.vermelho);});
Plotly.newPlot("g_dec", [{type:"bar", orientation:"h", y:nomes, x:vals.map(function(v){return v/D.val.sementes*100;}), marker:{color:cores},
  text:vals.map(function(v){return Math.round(v/D.val.sementes*100)+"%";}), textposition:"outside", hovertemplate:"%{x:.0f}%<extra></extra>"}],
  lay({margin:{l:250,r:40,t:10,b:45}, xaxis:{title:"% das repetições", range:[0,100]}, yaxis:{automargin:true}}), {displayModeBar:false, responsive:true});
var bins = D.val.aa_p_hist;
Plotly.newPlot("g_p", [{type:"bar", x:bins.map(function(_,i){return (i*0.05+0.025).toFixed(3);}), y:bins, marker:{color:C.azul}, hovertemplate:"%{y} testes<extra></extra>"}],
  lay({height:260, xaxis:{title:"Valor-p"}, yaxis:{title:"Testes"}, bargap:.05}), {displayModeBar:false, responsive:true});
</script>
</body></html>"""


def gerar() -> str:
    plano, res, val, saude = _ler("plano"), _ler("resultados"), _ler("validacao"), _ler("saude")
    dec = res["decisao"]
    n_lancar = val["decisoes"].get("Lançar", 0)
    if dec == "Lançar":
        resumo = (f"A campanha elevou a reativação em {_pp(res['diferenca'])} e a faixa provável fica toda acima de zero. "
                  f"O cancelamento subiu {_pp(res['cancel_dif'])}, dentro do limite de 0,5 ponto.")
    elif dec.startswith("Inconclusivo"):
        resumo = (f"A reativação foi {_pp(res['diferenca'])} maior com a campanha, mas a faixa provável ({_pp(res['ic_newcombe'][0])} a {_pp(res['ic_newcombe'][1])}) "
                  f"inclui zero e também inclui o efeito que importa (+1 ponto). Os dados não permitem dizer que a campanha funciona nem que não funciona. "
                  f"Recomendação: ampliar o teste antes de lançar para todos. O cancelamento subiu {_pp(res['cancel_dif'])}, perto do limite de 0,5 ponto, e merece acompanhamento.")
    else:
        resumo = f"Reativação {_pp(res['diferenca'])} e cancelamento {_pp(res['cancel_dif'])}: a regra de decisão não foi atendida."

    def leit(ok, txt_ok, txt_no):
        return txt_ok if ok else txt_no

    rep = {
        "__ELEG__": _pt(plano["elegiveis"]), "__NTOT__": _pt(res["n_controle"] + res["n_tratamento"]), "__N__": _pt(plano["n_por_grupo"]),
        "__TAXA__": _pct(plano["taxa_base"], 0), "__EFEITO__": "+1 ponto percentual",
        "__DECISAO__": dec.split(" (")[0] if dec != "Inconclusivo: ampliar o teste" else "ainda inconclusivo, ampliar o teste",
        "__RESUMO__": resumo,
        "__TC__": _pct(res["taxa_controle"], 2), "__TT__": _pct(res["taxa_tratamento"], 2),
        "__XC__": _pt(res["reativados_controle"]), "__XT__": _pt(res["reativados_tratamento"]),
        "__NC__": _pt(res["n_controle"]), "__NT__": _pt(res["n_tratamento"]),
        "__DIF__": _pp(res["diferenca"]), "__IC__": f"{_pp(res['ic_newcombe'][0])} a {_pp(res['ic_newcombe'][1])}",
        "__RINC__": _rs(res["receita_incremental"]), "__RINC_IC__": f"{_rs(res['receita_incremental_ic'][0])} a {_rs(res['receita_incremental_ic'][1])}",
        "__RC__": "R$ " + _pt(res["receita_controle"], 2), "__RT__": "R$ " + _pt(res["receita_tratamento"], 2),
        "__RDIF__": ("+" if res["receita_dif"] >= 0 else "−") + "R$ " + _pt(abs(res["receita_dif"]), 2),
        "__RIC__": f"R$ {_pt(res['receita_ic'][0], 2)} a R$ {_pt(res['receita_ic'][1], 2)}",
        "__CC__": _pct(res["cancel_controle"], 2), "__CT__": _pct(res["cancel_tratamento"], 2),
        "__CDIF__": _pp(res["cancel_dif"]), "__CIC__": f"{_pp(res['cancel_ic'][0])} a {_pp(res['cancel_ic'][1])}",
        "__LEIT1__": leit(res["primaria_ok"], "Efeito detectado.", "Faixa inclui zero: efeito não confirmado."),
        "__LEIT2__": leit(res["receita_ic"][0] > 0, "Aumento detectado.", "Faixa inclui zero: a receita segue o mesmo padrão da reativação."),
        "__LEIT3__": leit(res["protecao_ok"], "Dentro do limite de +0,5 p.p., mas com aumento detectável.", "Acima do limite."),
        "__P__": _pt(res["p"], 3),
        "__SEM__": _pt(val["sementes"]), "__LANC__": _pct(n_lancar / val["sementes"], 0), "__REP__": _pt(val["repeticoes"]),
        "__FP__": _pct(val["aa_falso_positivo"]), "__PODER__": _pct(val["poder_empirico"]), "__COB__": _pct(val["cobertura_ic"]),
        "__ESPIAR__": _pct(val["fpr_espiando"]), "__OLH__": str(val["olhadas"]),
        "__SRM__": f"valor-p de {_pt(saude['p_srm'], 2)}, divisão correta",
    }
    dados = {"res": res, "plano": plano, "val": val}
    html = MODELO
    for k, v in rep.items():
        html = html.replace(k, v)
    html = html.replace("__DADOS__", json.dumps(dados, ensure_ascii=False, default=float)).replace("__PLOTLY__", get_plotlyjs())
    verificar_privacidade(html)
    assert "__" not in html.replace("__PLOTLY__", "").split("<script>")[0], "marcador não substituído"
    return html


if __name__ == "__main__":
    destino = RAIZ / "reports" / "relatorio.html"
    destino.write_text(gerar(), encoding="utf-8")
    print(f"{destino} ({destino.stat().st_size/1e6:.1f} MB)")
