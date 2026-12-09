# What 聖嚴法師 cites — a 5% sample of 法鼓全集 2020

*2026-12-09. 201 chapters sampled, out of 3,971. Method and scripts are in
`tools/quanji_sample/`. This is a sample: read every number as ±, not as a census.*

## Why
The [wiki](../wiki/README.md) covers 29 sources at a breadth-first level. This sample
asks which of them his writing actually leans on, so that depth goes where tracing will
need it.

## Method
- A stratified random sample of 5% per 輯 (minimum 4), fixed seed. 201 chapters, about
  676k characters of text.
- Three signals were extracted from the 2020 reader's HTML:
  1. **Footnotes.** The reader marks `authordot` (his own notes) and `editordot` (notes
     added by the 2020 editors). Editor notes often carry CBETA-style locators, for
     example 「（T1, no. 26, p. 487c14-20）」.
  2. **Titles named in the running text**, i.e. 《…》.
  3. **People named in the running text.**
- Titles were categorised by a hand list for the frequent ones and suffix rules for the
  rest (經 → sutra, 論 → śāstra, 錄 → records …). One third of title *mentions* stayed
  unclassified. A spot check shows these are mostly his own books, 法鼓山 年鑑 and
  periodicals, and the Tibetan tantra titles in 西藏佛教史.

## Findings

### 1. Footnoted locators are rare; unlocated references are the norm
| signal | chapters (of 201) |
|---|---|
| any 《title》 in the text | **131 (65%)** |
| a canonical work named (sutra, śāstra, vinaya, Chinese exegesis, Chan records, histories) | 91 (45%) |
| quotation markers (云「…」, 說：「…」 …) | 87 (43%), 468 markers |
| any editor footnote | 45 (22%) |
| an editor footnote with a **canonical locator** | **27 (13%)** |
| his own footnotes | 2 (1%), both scholarly chapters |

**Consequence:** about 13% of chapters come with a ready-made CBETA locator. In most
chapters the reference is a title, a paraphrase or an unlocated quotation. The core
tracing job is therefore **finding the passage he means**, not following a footnote.

### 2. The canon he names is the Chinese canon, i.e. CBETA
- Editor locators: **T (大正藏) 49, R (卍續藏, old Xinwenfeng numbering) 9, P (永樂北藏) 1**.
  All of them resolve to CBETA collections. R needs CBETA's R-to-X concordance.
- Most-cited locator: **T51n2076 《景德傳燈錄》**, 10 references.
- Sutras named most often (mentions / chapters):
  - 法華經 71/15
  - 金剛經 59/16
  - 楞嚴經 31/17
  - 華嚴經 35/12
  - 六祖壇經 27/12 (32 mentions in up to 14 chapters counting 壇經)
  - 心經 13/8
  - 大智度論 12/9
  - 維摩經 21/6
  - 阿含經 10/6
- Chinese exegesis: 教觀綱宗 20/4, 摩訶止觀 9/3, 法華文句 8/2.
- Histories and Chan lineage texts: 景德傳燈錄, 高僧傳, 宋高僧傳, 付法藏因緣傳, 傳法正宗記.
- **Pāli and Sanskrit originals almost never appear.** 尼柯耶 has 2 mentions in 1 chapter.
  He works from Chinese translations.

### 3. The earlier and modern masters he names
Chapters naming each (of 201), with substring false positives removed for 東初
(excluding 東初禪寺) and 成一:

| master | chapters | source in our wiki |
|---|---|---|
| 惠能 / 六祖 | 20 | CBETA (壇經 T48n2007/2008) |
| **太虛** | **19** | CBETA `TX` — **outside CBETA's CC licence** ([印順 page](../wiki/yinshun.md)) |
| **印順** | **17** | CBETA `Y` — **outside CBETA's CC licence** |
| **東初** (his teacher) | **14** | [dongchu.dila.edu.tw](../wiki/dongchu.md) |
| 臨濟 | 9 | CBETA T47 |
| 智者 / 智顗 | 8 | CBETA |
| 蕅益 / 智旭 | 8 | CBETA (嘉興藏 J / X) |
| 蓮池 / 袾宏 | 7 | CBETA |
| 弘一 | 5 (one false positive, 「弘一乘法」, removed) | CBETA G, 35 律學 works ([wiki](../wiki/hongyi.md)) |
| 虛雲 | 5 | print only ([wiki](../wiki/xuyun.md)) |
| 白聖, 成一, 星雲 | 5 / 5 / 6 | contemporaries; mostly events (輯 03, 06), not doctrine |

### 4. Other things he cites
- **Periodicals**, 31 chapters. 《人生》 appears in 12, 《法鼓》 in 6, plus 菩提樹 and the
  newspapers. The 人生 archive (1949– ) is a real tracing target; see
  [東初](../wiki/dongchu.md) and the [數位典藏](../wiki/shengyen-digital-archive.md).
- **His own works**, 14 or more chapters: cross-references inside 全集.
- **Non-Buddhist classics**, 14 chapters: the Bible, 道德經, 論語/孟子, 易經, the Vedas. These
  are outside every source in our inventory.

### 5. It depends on the 輯
- **07 經典釋義**: 18 of 21 chapters name a canonical work.
- **08 生活佛法**: 3 of 32.
- 03, 04 and 06 sit in between. In 06 (自傳、遊記) the references are mostly people and
  places.

A tracing tool will be used mostly on 01, 02, 04 and 07.

## What this means for the source wiki
1. **CBETA deserves the most depth**, specifically:
   - its locators (T/X/J line numbers);
   - its R-to-X concordance;
   - its parallel data, for the 阿含 cases.
2. **The 印順文教基金會 permission is the most valuable external one.** It covers 印順 and
   太虛, the two most-named modern masters after his own teacher.
3. **東初** is the third most-named master and the source of 人生. The [dongchu](../wiki/dongchu.md)
   page deserves a second visit.
4. ~~Two masters missing from the inventory: 弘一 and 虛雲~~ — added 2026-12-09.
5. **Sources with low priority for tracing**, kept as researcher extensions:
   - Pāli: VRI, SuttaCentral, 莊春江;
   - Sanskrit: DSBC, GRETIL, Mangalam;
   - Tibetan: BDRC, 84000;
   - English: BDK;
   - Polyglotta.

   The exception is the 阿含 cases, where the 莊春江 and SuttaCentral parallels help.
6. Editor notes are themselves a dataset. Their 57 locators in this sample suggest
   roughly 1,000+ across the whole 全集. **Harvesting them gives a ready-made reference
   graph.** The text is DILA's markup and 法鼓山's copyright, so this is a question for the
   publisher meeting.

## Limits
- n = 201. Small categories (vinaya, ritual) are noise-level.
- Title extraction sees 《…》 only. It misses 〈…〉 chapter titles and every unnamed
  allusion, so real reference density is higher.
- Name matching is by substring. Two known false-positive cases were corrected; others may
  remain.
