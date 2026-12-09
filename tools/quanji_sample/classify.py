import json,re,os,html,collections as C,sys
d=json.load(open('qj/result.json'))
M={
'sutra':'楞嚴經 金剛經 法華經 華嚴經 心經 維摩經 阿含經 地藏菩薩本願經 增一阿含經 梵網經 大般若經 涅槃經 圓覺經 優婆塞戒經 藥師經 地藏經 阿彌陀經 般若經 中阿含經 阿閦佛國經 瓔珞經 勝鬘經 楞嚴 大日經 大般涅槃經 楞伽經 如來藏經 無量壽經 法華 法句經 四十二章經 佛遺教經 金剛般若經 雜阿含經',
'vinaya':'四分律 五分律',
'indian_sastra':'大智度論 大乘起信論 俱舍論 中論 瑜伽師地論 入菩薩行',
'chan_records':'六祖壇經 壇經 景德傳燈錄 人天眼目',
'chinese_exegesis':'教觀綱宗 摩訶止觀 法華文句 四教儀集註 注維摩詰經 原人論',
'histories':'高僧傳 付法藏因緣傳 宋高僧傳 傳法正宗記 續高僧傳 清涼山志 佛祖歷代通載 佛祖統紀 大唐西域記',
'canon_as_collection':'大正藏 大藏經 卍續藏 西藏大藏經 一切經音義',
'ritual':'大悲懺',
'modern_buddhist_other':'太虛大師全書 中國禪宗史 印度之佛教 中日佛教交通史 東亞佛教史 華雨集',
'his_own':'法鼓全集 聖嚴法師學思歷程 法源血源 美好的晚年 悼念．遊化 歸程 聖嚴法師教默照禪 律制生活 火宅清涼 兩千年行腳 印度佛教史 戒律學綱要 學佛知津',
'periodicals':'人生 法鼓 天下 菩提樹 聯合報 中國時報 華岡佛學學報 中華佛學學報 覺世 禪通訊',
'non_buddhist':'舊約 新約 聖經 可蘭經 吠陀 道德經 老子 孝經 易經 中庸 西遊記 紅樓夢 印度通史 孟子 論語',
}
lut={t:k for k,v in M.items() for t in v.split()}
def cat(t):
    if t in lut: return lut[t]
    if re.search(r'(語錄|錄)$',t): return 'chan_records?'
    if re.search(r'經$',t): return 'sutra?'
    if re.search(r'律$',t): return 'vinaya?'
    if re.search(r'(論|頌)$',t): return 'sastra?'
    if re.search(r'(疏|鈔|記|釋|解|義)$',t): return 'exegesis?'
    if re.search(r'(傳|志|史)$',t): return 'histories?'
    return 'unclassified'
bc=C.Counter(); bch=C.Counter()
for t,(n,ch) in d['body_titles'].items():
    c=cat(t); bc[c]+=n; bch[c]+=1
tot=sum(bc.values())
for c,n in bc.most_common(): print(f"{c:24s} mentions {n:4d} ({100*n/tot:4.1f}%)  distinct titles {bch[c]}")
# chapters by category
raw='qj/raw'; chap=C.defaultdict(set)
ser=C.defaultdict(lambda:C.Counter()); nser=C.Counter()
for fn in os.listdir(raw):
    code=fn[:5]; s=fn[:2]; nser[s]+=1
    t=open(os.path.join(raw,fn),encoding='utf-8').read()
    b=re.sub(r'<(span|a)\b[^>]*class="notedot[^"]*"[^>]*>.*?</(span|a)>','',t,flags=re.S)
    b=html.unescape(re.sub(r'<[^>]+>','',b))
    cs={cat(x).rstrip('?') for x in re.findall(r'《([^《》]{1,40})》',b)}
    for c in cs: chap[c].add(fn); ser[s][c]+=1
print("\nchapters (of 201) citing at least one title of category:")
for c in sorted(chap,key=lambda c:-len(chap[c])): print(f"  {c:22s} {len(chap[c])}")
canon={'sutra','vinaya','indian_sastra','sastra','chan_records','chinese_exegesis','exegesis','histories','canon_as_collection'}
print("\nper series: chapters / chapters naming any canonical work")
for s in sorted(nser):
    k=sum(1 for fn in os.listdir(raw) if fn[:2]==s and fn in set().union(*[chap[c] for c in canon if c in chap]))
    print(f"  {s}: {nser[s]:3d} / {k}")
