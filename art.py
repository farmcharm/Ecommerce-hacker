# Homepage exhibit: slope chart. Same example store, credit by first touch vs last touch. Each side adds up to 100.
D=[('Social',34,6),('Organic search',26,18),('Paid search',22,38),('Affiliates',13,10),('Email',5,28)]
Y=lambda v:76+(40-v)*9.2
s=''
for hi in(False,True):
    for n,a,b in D:
        if (n=='Social')!=hi: continue
        c='#8a4a2c' if hi else '#8f8d88';t='#8a4a2c' if hi else '#191918';w=700 if hi else 500
        s+=f'<path d="M214 {Y(a):.0f}L424 {Y(b):.0f}" stroke="{c}" stroke-width="{5 if hi else 2.5}"/>'+''.join(f'<circle cx="{x}" cy="{Y(v):.0f}" r="{7 if hi else 5}" fill="{"#c9a24d" if hi else c}"/>' for x,v in((214,a),(424,b)))
        s+=f'<text x="198" y="{Y(a)+7:.0f}" text-anchor="end" font-weight="{w}" fill="{t}">{n} {a}%</text><text x="440" y="{Y(b)+7:.0f}" font-weight="{w}" fill="{t}">{b}% {n}</text>'
ART=f'<div class="exhibit"><svg viewBox="0 0 640 424" role="img" aria-label="Share of credit by first touch and last touch. Social 34% and 6%. Organic search 26% and 18%. Paid search 22% and 38%. Affiliates 13% and 10%. Email 5% and 28%." font-family="Schibsted Grotesk,Arial,sans-serif" font-size="20"><path d="M214 50V412M424 50V412" stroke="#d2d0cb" stroke-width="1.5"/><text x="214" y="30" text-anchor="middle" font-weight="700" fill="#191918">First touch</text><text x="424" y="30" text-anchor="middle" font-weight="700" fill="#191918">Last touch</text>{s}</svg></div>'
