import sys,re,os,html,json,collections as C
raw=sys.argv[1]
notes=[]; body_titles=C.Counter(); body_titles_ch=C.defaultdict(set); masters=C.Counter(); masters_ch=C.defaultdict(set)
per=[]
REF=re.compile(r'\b([A-Z]{1,2})(\d{1,3}), no\. ?(\d+[a-zA-Z]?)')
REFR=re.compile(r'\b(R)(\d{1,3}), p\.')
TITLE=re.compile(r'《([^《》]{1,40})》')
MAST=re.compile(r'([一-鿿]{2,3})(大師|禪師|法師|和尚|長老|尊者|祖師|老人)')
for fn in sorted(os.listdir(raw)):
    code=fn[:-5]; t=open(os.path.join(raw,fn),encoding='utf-8').read()
    # notes
    ch_notes=[]
    for m in re.finditer(r'<(?:span|a)\b([^>]*class="notedot (authordot|editordot)"[^>]*)>',t,re.S):
        a=m.group(1); kind=m.group(2)
        mc=re.search(r'data-bs-content="([^"]*)"',a,re.S)
        txt=html.unescape(mc.group(1)) if mc else ''
        refs=[f"{a}{int(b)}n{c}" for a,b,c in REF.findall(txt)]+[f"R{b}" for _,b in REFR.findall(txt)]
        notes.append(dict(code=code,kind=kind,text=txt,refs=refs,titles=TITLE.findall(txt)))
        ch_notes.append(kind)
    # body text without notes
    b=re.sub(r'<(span|a)\b[^>]*class="notedot[^"]*"[^>]*>.*?</(span|a)>','',t,flags=re.S)
    b=re.sub(r'<span class="note-inline inline">.*?</span>','',b)
    b=html.unescape(re.sub(r'<[^>]+>','',b))
    tl=TITLE.findall(b)
    for x in tl: body_titles[x]+=1; body_titles_ch[x].add(code)
    for n,s in MAST.findall(b):
        k=n+s
        masters[k]+=1; masters_ch[k].add(code)
    quotes=len(re.findall(r'[云說曰][：:]?「',b))
    per.append(dict(code=code,chars=len(b),titles=len(tl),notes_author=ch_notes.count('authordot'),notes_editor=ch_notes.count('editordot'),quote_markers=quotes))
json.dump(dict(notes=notes,per=per,body_titles={k:[v,len(body_titles_ch[k])] for k,v in body_titles.items()},masters={k:[v,len(masters_ch[k])] for k,v in masters.items()}),open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
