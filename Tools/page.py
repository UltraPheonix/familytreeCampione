"""Build the easy-to-read family page. Edit the text here, then run: python3 Tools/page.py"""
from html import escape as h
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
FS="https://www.familysearch.org/ark:/61903/1:1:"; FG="https://www.findagrave.com/memorial/"
# label, direct-line person, partner, place, sentence, partner's parents, siblings of direct person, records, confidence
C=lambda *a,**k:dict(rel=a[0],me=a[1],sp=a[2],place=a[3],say=a[4],**k)
DAD=[
C("Your parents",("Christopher Campione",""),("Meghan Smith",""),"","Your dad's side is on this tab. Your mom's side is on the other one."),
C("Your grandparents",("Joseph Angelo Campione",""),("Margret Caldwell",""),"","Margret's family hasn't been traced yet."),
C("Your great-grandparents",("Angelo Campione","1922 – 2020"),("Michaelina Interlicchio","1922 – 2013"),"Rochester and Brooklyn, New York","Angelo was the first of this line born in America. He went back to see his parents' town in Sicily in 1984.",
  pp="Alfred Interlicchio, born 1899 at Strongoli, and Rose Mineo, born 1902 at San Nicola dell'Alto, an Albanian-speaking village. Both in Calabria, not Sicily",sib="Vincenza, Tom, Jenny, and an older Angelo born in 1912",ssib="Rosalie, Carmela, Palma and Salvatore",
  rec=[("Angelo's obituary","https://www.dignitymemorial.com/obituaries/pompano-beach-fl/angelo-campione-9857366"),("1940 census",FS+"KQPP-FTB")]),
C("Your great-great-grandparents",("Giuseppe Angelo Campione","1875 – 1945"),("Caterina Lauria","about 1884 – 1962"),"Valguarnera, Sicily, then Rochester, New York","They brought the family to America. They married in Sicily in 1906 and were living in Rochester by 1918.",
  move="Sicily to America",pp="Angelo Lauria and Josepha Libona",sib="Ambrogio, Concetta, Josepha, Rosa and Filippo",ssib="Pipino, Francesco, Agata, Grazia and Rosaria",
  rec=[("Marriage, 1906",FS+"XQGC-SW5N"),("Draft card, 1917–18",FS+"WZQ4-ZCZM"),("Social Security record",FS+"6KMT-GH9R")]),
C("Your 3× great-grandparents",("Gaetano Campione","1851 – 1923"),("Vincenza Mugavero","born about 1855"),"Valguarnera, Sicily","They married at 21 and 18. Two of their sons, Giuseppe and Filippo, left for Rochester.",
  pp="Ambrogio Mugavero and Caterina Gianforte",rec=[("Birth, 1851",FS+"XQ84-PGZZ"),("Marriage, 1873",FS+"6NZQ-ZZ1X"),("Death, 1923",FS+"XQXB-Q3RD")]),
C("Your 4× great-grandparents",("Giuseppe Campione","about 1803 – 1855"),("Concetta Sottile","born 1830"),"Valguarnera, Sicily","He was 45 and she was 19 when they married. He died when their son Gaetano was three.",
  pp="Luigi Sottile and Sebastiana di Sano",rec=[("Marriage, 1850",FS+"6NZQ-NNFW"),("His death, 1855",FS+"6NZQ-9TMF"),("Her birth, 1830",FS+"XQ84-6FDX")]),
C("Your 5× great-grandparents",("Gaetano Campione","died 1841"),("Gaetana Ferrera","died 1847"),"Valguarnera, Sicily","His death record is what gives us the next generation back.",
  pp="Vittorio Ferrera and Appolonia Facchino",rec=[("His death, 1841",FS+"6NZ3-YZ7N"),("Her death, 1847",FS+"6NZQ-SDZL")]),
C("Your 6× great-grandparents",("Giuseppe Campione","about 1729 – 1784"),("Maria Brunitto",""),"Valguarnera, Sicily","The furthest back we can go on this side so far. Their names are on record. His dates come from a burial that is very probably his.",
  conf="Likely",rec=[("Named in his son's death, 1841",FS+"6NZ3-YZ7N"),("Burial, 1784",FS+"X78S-J75N")]),
]
LK="Likely"; NP="Not proven"
MEM="https://en.wikisource.org/wiki/Genealogical_Memoir_of_the_Chase_Family"; KEN="https://www2.kenyon.edu/Khistory/chase/biography/genealogy.htm"
MOM=[
C("Your parents",("Meghan Smith",""),("Christopher Campione",""),"","Your mom's side is on this tab. Your dad's side is on the other one."),
C("Your grandparents",("James Urey Smith III",""),("Catherine Elizabeth Smith",""),"Louisville, Kentucky","He was a lawyer in Louisville. Catherine's birth family hasn't been traced yet."),
C("Your great-grandparents",("James Urey Smith Jr.","1914 – 1977"),("Mary Margaret Fitzpatrick","1921 – 2002"),"Louisville, Kentucky","The name, city and career all fit, and you thought so too. One record naming father and son would settle it. Mary Margaret's name comes from an online tree.",
  conf=LK,sib="Sylvester Russell Smith (1921–1973)",rec=[("1930 census",FS+"XMXW-4SJ"),("Draft card, 1940",FS+"QPCX-9K88")]),
C("Your great-great-grandparents",("James Urey Smith","1879 – 1925"),("Elizabeth Caldwell Russell","1888 – 1976"),"Princeton, Kentucky","The family's house in Princeton is now a museum called Adsmore.",
  pp="Sylvester A. Russell and Lucinda Caldwell",sib="Maggie, Mayme, Katharine, Shell and Selina. Selina married a former governor of Wyoming",rec=[("Marriage, 1912",FS+"Q2QD-V75C"),("His grave",FG+"121928402/james-u-smith")]),
C("Your 3× great-grandparents",("John Parker Smith","1836 – 1911"),("Nancy Bond Kevil","1852 – 1916"),"Princeton, Kentucky","He ran a grocery, then the Commercial Hotel.",
  pp="Probably James Early Kevil (1822–1898); her mother isn't known yet",sib="Nine, including Tryon, James Early, Mildred, Firman and Frances",rec=[("Marriage, 1869",FS+"Q28Z-CPK3"),("1880 census",FS+"MCC7-LV4")]),
C("Your 4× great-grandparents",("Ransford Smith","1793 – 1868"),("Catharine Graves Howard","1803 – 1857"),"Vermont, then Kentucky","He served in the War of 1812, then moved west to Kentucky with his brother Addison.",
  move="Vermont to Kentucky",conf=LK,sib="Asa, Narcissa, Addison, Jehosheba, Marcia, Lucia, Benjamin, Olivia, Dudley and Daniel",rec=[("His memorial",FG+"85062312/ransford-smith")]),
C("Your 5× great-grandparents",("Lois Chase","1756 – 1832"),("Benjamin Smith","1753 – 1822"),"Bethel, Vermont","From here the tree follows Lois, because her family can be traced further. Benjamin's parents aren't known yet.",
  conf=LK,sib="Thirteen, including a bishop and a US senator",rec=[("Chase family history",KEN),("Benjamin's memorial",FG+"67929362/benjamin-smith")]),
C("Your 6× great-grandparents",("Dudley Chase","1730 – 1814"),("Alice Corbett","1733 – 1813"),"Massachusetts, then Cornish, New Hampshire","They had fourteen children.",conf=LK,pp="Daniel Corbett and Sarah Jones",sib="Samuel, Jonathan, Sarah, Elizabeth, Solomon, Anne and Mary",rec=[("Chase family history",KEN)]),
C("Your 7× great-grandparents",("Samuel Chase","1707 – 1800"),("Mary Dudley","1711 – 1789"),"Massachusetts, then Cornish, New Hampshire","He lived to 92.",conf=LK,pp="Samuel Dudley and his wife Abigail",rec=[("Chase memoir, 1869",MEM)]),
C("Your 8× great-grandparents",("Daniel Chase","1685 – 1769"),("Sarah March","1685 – 1770"),"Newbury, Massachusetts","Daniel was a twin.",conf=LK,rec=[("Chase memoir, 1869",MEM)]),
C("Your 9× great-grandparents",("Moses Chase","1663 – 1743"),("Ann Follansbee","died 1708"),"Newbury, Massachusetts","The youngest of eleven children.",conf=LK,rec=[("Chase memoir, 1869",MEM)]),
C("Your 10× great-grandparents",("Aquila Chase","died 1670"),("Ann Wheeler","died 1687"),"England, then Newbury, Massachusetts","He came from England and was given land in New Hampshire in 1640.",
  move="England to America",conf=LK,pp="John Wheeler and Agnes Yeoman, of Salisbury in England",rec=[("Chase memoir, 1869",MEM)]),
C("Perhaps your 11× great-grandparents",("Aquila Chase","baptised 1580"),("Wife's name uncertain",""),"Chesham, England","This is a guess based on the rare name Aquila. Even the book that suggests it says there's no proof.",conf=NP,rec=[("Chase memoir, 1869",MEM)]),
C("Perhaps your 12× great-grandparents",("Richard Chase","baptised 1542"),("Joan Bishop","married 1564"),"Chesham, England","Only yours if the step before is right.",conf=NP,rec=[("Chase memoir, 1869",MEM)]),
]
def tile(p,cls):
    return f'<div class="who {cls}"><b>{h(p[0])}</b>'+(f'<span>{h(p[1])}</span>' if p[1] else '')+'</div>'
def card(c):
    conf=c.get("conf",""); cl={"Likely":"lk","Not proven":"np"}.get(conf,"")
    o=[]
    if c.get("move"): move=f'<p class="move">Moved: {h(c["move"])}</p>'
    else: move=""
    o.append(f'<li class="gen {cl}"><div class="top"><h3>{h(c["rel"])}</h3>'+(f'<span class="tag {cl}">{conf}</span>' if conf else '')+'</div>')
    o.append('<div class="pair">'+tile(c["me"],"me")+tile(c["sp"],"sp")+'</div>')
    if c["place"]: o.append(f'<p class="place">{h(c["place"])}</p>')
    o.append(move+f'<p class="say">{h(c["say"])}</p>')
    first=c["me"][0].split()[0]; sf=c["sp"][0].split()[0]
    rows=[(f"{first}'s brothers and sisters",c.get("sib")),(f"{sf}'s parents",c.get("pp")),(f"{sf}'s brothers and sisters",c.get("ssib"))]
    rows=[r for r in rows if r[1]]
    if rows or c.get("rec"):
        lab="More family and records" if rows else "See the records"
        o.append(f'<details><summary>{lab}</summary><dl>'+''.join(f'<dt>{h(a)}</dt><dd>{h(b)}</dd>' for a,b in rows))
        if c.get("rec"): o.append('<dt>Records</dt><dd class="recs">'+''.join(f'<a href="{h(u)}">{h(t)}</a>' for t,u in c["rec"])+'</dd>')
        o.append('</dl></details>')
    return ''.join(o)+'</li>'
CSS='''
/* Layout: one column, two tabs. Styled after Tools/viewer.html: limestone paper, Georgia headings,
   uppercase brown eyebrows, soft cards, and the viewer's connector line down the generations. */
:root{--paper:#faf8f1;--card:#fffefa;--fg:#243f39;--soft:#516a63;--line:#dadfd6;--rule:#c4d3c9;
--eyebrow:#825130;--dad:#155349;--mom:#2b4a86;--on:#ffffff;--you:#a96338;--onyou:#ffffff;
--lk:#7a4f12;--lkbg:#f6e7cf;--np:#8d2f2a;--npbg:#f6dedc;--branch:#82a39a;
--serif:Georgia,"Times New Roman",serif;--sans:system-ui,-apple-system,"Segoe UI",sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--paper:#121a18;--card:#18211f;--fg:#e8efea;--soft:#a9bdb6;--line:#2c3a36;--rule:#2c3a36;
--eyebrow:#d79b6a;--dad:#4fb89a;--mom:#8fa9ee;--on:#0d1413;--you:#d9814f;--onyou:#1a0f08;
--lk:#f0c789;--lkbg:#3a2c16;--np:#f3aaa4;--npbg:#3e1f1d;--branch:#3f5a53;color-scheme:dark}}
:root[data-theme="dark"]{--paper:#121a18;--card:#18211f;--fg:#e8efea;--soft:#a9bdb6;--line:#2c3a36;--rule:#2c3a36;
--eyebrow:#d79b6a;--dad:#4fb89a;--mom:#8fa9ee;--on:#0d1413;--you:#d9814f;--onyou:#1a0f08;
--lk:#f0c789;--lkbg:#3a2c16;--np:#f3aaa4;--npbg:#3e1f1d;--branch:#3f5a53;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--fg);font:16px/1.55 var(--sans);overflow-wrap:break-word}
main{max-width:720px;margin:0 auto;padding-block:36px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--serif);font-weight:normal;margin:0;line-height:1.1}
h1{font-size:clamp(34px,8vw,48px);letter-spacing:-.025em}h2{font-size:26px;letter-spacing:-.01em}h3{font-size:20px}
p,ol,dl,dd{margin:0}
.eyebrow{display:block;font:600 12px/1.6 var(--sans);letter-spacing:.13em;text-transform:uppercase;color:var(--eyebrow)}
.intro{margin-top:10px;color:var(--soft)}
.tabs{display:flex;gap:7px;flex-wrap:wrap;padding:16px 0;border-block:1px solid var(--rule);margin:22px 0}
.tabs button{flex:1 1 220px;min-width:0;text-align:left;font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:9px;padding:11px 13px;cursor:pointer}
.tabs b{display:block;font-size:17px}.tabs span{display:block;font-size:13.5px;line-height:1.35;color:var(--soft)}
.tabs [aria-selected=true]{background:var(--side);border-color:var(--side);color:var(--on)}.tabs [aria-selected=true] span{color:var(--on)}
#t-dad,#dad{--side:var(--dad)}#t-mom,#mom{--side:var(--mom)}
:focus-visible{outline:2px solid var(--side,var(--dad));outline-offset:2px}
.key{color:var(--soft);font-size:14.5px}
.you{display:inline-block;margin:14px 0 0 13px;background:var(--you);color:var(--onyou);font:600 15px var(--sans);border-radius:9px;padding:9px 15px}
ol{list-style:none;padding:0}
.gen{position:relative;margin-top:26px;background:var(--card);border:1px solid var(--line);border-radius:15px;padding:18px}
.gen::before{content:"";position:absolute;left:34px;top:-27px;height:27px;border-left:1px solid var(--branch)}
.gen.np::before{border-left-style:dashed}
.top{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin-bottom:12px}
.tag{flex:none;font:600 11.5px/1.5 var(--sans);letter-spacing:.06em;text-transform:uppercase;border-radius:6px;padding:3px 8px}
.tag.lk{background:var(--lkbg);color:var(--lk)}.tag.np{background:var(--npbg);color:var(--np)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.who{border:1px solid var(--line);border-radius:10px;padding:10px 12px;min-width:0}
.who b{display:block;font:normal 18px/1.25 var(--serif)}.who span{display:block;font-size:13.5px;margin-top:3px;color:var(--soft)}
.me{background:var(--side);border-color:var(--side);color:var(--on)}.me span{color:var(--on);opacity:.85}
.np .me{background:transparent;color:var(--fg);border-style:dashed}.np .me span{color:var(--soft)}
.place{margin-top:12px;font-weight:600}.move{margin-top:3px;color:var(--eyebrow);font:600 13px var(--sans);letter-spacing:.04em;text-transform:uppercase}
.say{margin-top:5px}
details{margin-top:10px;border-top:1px solid var(--line);padding-top:4px}
summary{cursor:pointer;color:var(--side);font-weight:600;padding:7px 0;font-size:15px}
dt{font:600 12px/1.6 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--eyebrow);margin-top:10px}dt:first-child{margin-top:2px}
.recs{display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:2px}a{color:var(--side,var(--dad));text-underline-offset:3px}.recs a{padding:4px 0}
.end{margin-top:26px;padding:0 13px;color:var(--soft)}
section.more{margin-top:46px;border-top:1px solid var(--rule);padding-top:12px}
.more h2{margin-top:8px}.more ul{list-style:none;margin:14px 0 0;padding:0}
.more li{padding:13px 0;border-top:1px solid var(--line)}.more li b{display:block;font:normal 18px var(--serif)}
@media (max-width:360px){.pair{grid-template-columns:1fr}}
'''
BODY=f'''<main>
<span class="eyebrow">Family history &nbsp;/&nbsp; Private archive</span>
<h1>Campione family tree</h1>
<p class="intro">Start with you and scroll down to go back in time. Each couple below is the parents of the one above.</p>
<div class="tabs" role="tablist" aria-label="Side of the family">
<button id="t-dad" role="tab" aria-controls="dad" aria-selected="true"><b>Dad's side</b><span>Sicily, back to about 1729</span></button>
<button id="t-mom" role="tab" aria-controls="mom" aria-selected="false"><b>Mom's side</b><span>Kentucky and New England, back to the 1600s</span></button>
</div>
<div id="dad" role="tabpanel" aria-labelledby="t-dad">
<p class="key">The filled box in each pair is your direct ancestor.</p>
<div class="you">You, Joseph</div><ol>{''.join(map(card,DAD))}</ol>
<p class="end">Next step: the town's handwritten baptism books, which could name Giuseppe's parents.</p></div>
<div id="mom" role="tabpanel" aria-labelledby="t-mom" hidden>
<p class="key">The filled box in each pair is your direct ancestor.</p>
<div class="you">You, Joseph</div><ol>{''.join(map(card,MOM))}</ol></div>
<section class="more"><span class="eyebrow">Reading this page</span><h2>How sure are we?</h2><ul>
<li><b>No label</b>Backed by records, or you told us.</li>
<li><span class="tag lk">Likely</span> Good evidence, but a key record still needs checking. On your mom's side this is mostly published family histories.</li>
<li><span class="tag np">Not proven</span> Someone's guess. Don't count on it.</li></ul></section>
<section class="more"><span class="eyebrow">Collateral lines</span><h2>Well-known relatives</h2>
<p class="intro">All on your mom's side. The three Chases depend on the "Likely" steps above.</p><ul>
<li><b>Salmon P. Chase, 1808–1873</b>Lincoln's Treasury Secretary, then Chief Justice of the United States. Nephew of Lois Chase.</li>
<li><b>Philander Chase, 1775–1852</b>Bishop who founded Kenyon College in Ohio. Brother of Lois Chase.</li>
<li><b>Dudley Chase, 1771–1846</b>US senator for Vermont. Brother of Lois Chase.</li>
<li><b>John E. Osborne, 1858–1943</b>Governor of Wyoming. Married Selina Smith, sister of your great-great-grandfather James Urey Smith.</li></ul></section>
<section class="more"><span class="eyebrow">The full archive</span><h2>Want everyone?</h2><p class="intro">The <a href="Family%20tree.html">full tree</a> has all 196 people, with a search box and every source.</p></section>
</main>
<script>
(()=>{{const ids=["dad","mom"];const show=(id,f)=>{{ids.forEach(i=>{{const on=i===id;document.getElementById(i).hidden=!on;const t=document.getElementById("t-"+i);t.setAttribute("aria-selected",on);t.tabIndex=on?0:-1;if(on&&f)t.focus()}})}};
ids.forEach((i,n)=>{{const t=document.getElementById("t-"+i);t.onclick=()=>{{show(i);try{{history.replaceState(null,"","#"+i)}}catch(e){{}}}};t.onkeydown=e=>{{if(e.key==="ArrowRight"||e.key==="ArrowLeft")show(ids[1-n],true)}}}});
const r=()=>show(location.hash==="#mom"?"mom":"dad");addEventListener("hashchange",r);r()}})()
</script>'''
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap">'
META='<title>Campione family tree</title>\n<meta name="claude:search" content="An interactive family tree for the Campione and Smith families, built for a phone. Pick Dad\'s side or Mom\'s side and scroll back through the generations, from today to Sicily in the 1700s and New England in the 1600s. Each couple shows how they are related, where they lived and the records behind them. Also called an ancestry chart, pedigree or genealogy page.">\n<meta name="claude:viewport-fit-sides" content="cover">\n'
inner=META+FONT+f'\n<style>{CSS}</style>\n'
(ROOT/"Results"/"The line.html").write_text('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+inner+'</head><body>\n'+BODY+'\n</body></html>\n',encoding="utf-8")
if len(sys.argv)>1: Path(sys.argv[1]).write_text(inner+BODY+'\n',encoding="utf-8")
print("Built Results/The line.html")
