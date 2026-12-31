def box(x,y,w=96,h=60,d=24):
    return (f'<path d="M{x+w} {y}l{d}-{d//2}v{h}l-{d} {d//2}z" fill="#b8703a"/><path d="M{x} {y}l{d}-{d//2}h{w}l-{d} {d//2}z" fill="#ffd9ae"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#eda566"/>'
     f'<path d="M{x+w/2-9} {y}h18v{h}h-18z" fill="#ffe7c9" opacity=".75"/><path d="M{x+w/2-9+d} {y-d/2}h18l-{d} {d/2}h-18z" fill="#fff3e0"/><path d="M{x+10} {y+h-14}h20M{x+10} {y+h-22}h12" stroke="#9c5a2b" stroke-width="3"/>')
def card(x,y,t,s):
    return f'<g><rect x="{x+4}" y="{y+6}" width="170" height="58" rx="12" fill="#111318" opacity=".28"/><rect x="{x}" y="{y}" width="170" height="58" rx="12" fill="#fff"/><circle cx="{x+28}" cy="{y+29}" r="14" fill="#425cfb"/><path d="M{x+21} {y+29}l5 6 10-12" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><text x="{x+52}" y="{y+25}" font-weight="800" font-size="16" fill="#111318">{t}</text><text x="{x+52}" y="{y+44}" font-weight="500" font-size="14" fill="#4a4f5e">{s}</text></g>'
base=410;s=''
for i,(x,n) in enumerate([(26,1),(162,2),(298,3),(434,5)]):
    s+=f'<path d="M{x-6} {base}h126l30-15h-120z" fill="#2338b8"/>'
    for k in range(n): s+=box(x,base-60*(k+1))
bag='<g transform="translate(448 30)"><path d="M20 30V16q0-18 20-18t20 18v14" fill="none" stroke="#111318" stroke-width="6" stroke-linecap="round"/><path d="M4 24h72l7 56H-3z" fill="#ffd84a"/><path d="M56 24h20l7 56H60z" fill="#e0b41f"/><circle cx="21" cy="36" r="3.5" fill="#111318"/><circle cx="59" cy="36" r="3.5" fill="#111318"/></g>'
ART=f'<div class="art"><svg viewBox="0 0 600 440" role="img" aria-label="Stacks of shipping boxes that get taller from left to right, with a yellow shopping bag on top and new order messages beside them" font-family="Figtree,sans-serif"><circle cx="330" cy="215" r="205" fill="#6d82ff"/><circle cx="330" cy="215" r="150" fill="#8b9cff"/><rect x="0" y="392" width="600" height="40" rx="20" fill="#3148de"/>{s}{bag}{card(20,215,"New order","2 items")}{card(118,120,"New order","3 items")}{card(230,28,"New order","5 items")}</svg></div>'
