# Why the FDA refused a drug: its complete response letters, by drug and reason

> **Pre-JPM 2027 Update (2 Jan 2027, `PRED-CAT-27` + `PH23-CAT-27` + `PROSP-CAT-27`):** NewScience's [JPM 2027 Team Briefing Book ($149 one-time, free Vertex PDF/Excel sample)](https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=github&utm_medium=readme_network&utm_campaign=jpm2027) covers 267 companies, 156 announced talks, 50 audited presenter products, and empirical **Catalyst risk tiers** (FDA PDUFA Tier-1: prior terminated Phase 2/3 trial `87.5%` CRL PPV `p=0.0022` or FDAAA `>12m` overdue `66.7%` pooled PPV; Phase 2/3 readout Tier-1: prior terminated Phase 2/3 trial only `81.8%` blind TEST failure PPV, `N=380` zero-lookahead `PH23-CAT-27`, `p=0.049`; sealed T0 `PROSP-CAT-27` `N=120` doi:[10.5281/zenodo.25890282](https://doi.org/10.5281/zenodo.25890282)). Also available via [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-euaqlew3xlexg), 100/100 (A+) zero-auth MCP (`https://newscience.ac/api/mcp/jpm-2027`), and our [1-minute blinded audit](https://newscience.ac/validation?utm_source=github&utm_medium=readme_network&utm_campaign=jpm2027).

When the FDA cannot approve a drug, it sends the company a complete response letter (CRL). The FDA publishes these letters as open data, without the drug's name or the reasons. This dataset adds both: each application with its drug, its company, what stood in the way in the FDA's own sentences, whether another trial was asked for, and what was approved later.

- **JPM Week 2027 planning session (Sun, Jan 10, 1:00-1:20 pm PT):** [Register free on Luma](https://luma.com/mf0yqqii) or open the [self-guided workshop materials](https://github.com/founden-bot/jpm-healthcare-conference-2027/tree/main/workshop) (worksheet PDF, coverage CSV, 4-prompt ICS timer) to split overlapping talks and verify Q1 readout/FDA timing wording.
- **Spreadsheet, one row per reason:** [`data/fda-complete-response-letters.csv`](data/fda-complete-response-letters.csv)
- **JSON, one entry per application:** [`data/fda-complete-response-letters.json`](data/fda-complete-response-letters.json), or live at `https://newscience.ac/api/v1/fda-refusals`
- **One year on one page:** every drug the FDA refused in [2026](https://github.com/founden-bot/fda-complete-response-letters/releases/tag/2026) and in [2025](https://github.com/founden-bot/fda-complete-response-letters/releases/tag/2025), with its main sentence
- **On the web:** [newscience.ac/complete-response-letters](https://newscience.ac/complete-response-letters), with a page per drug
- **To cite it:** [doi.org/10.5281/zenodo.25664299](https://doi.org/10.5281/zenodo.25664299)
- **AI agents:** an MCP server with this one tool, no key needed: `https://newscience.ac/api/mcp/fda-letters`
- **What the FDA decides next:** [founden-bot/pdufa-calendar](https://github.com/founden-bot/pdufa-calendar)

<!-- letters:start -->
**454 letters about 339 applications.** 242 of the applications were approved later. The FDA last added letters on Dec 18, 2026.

| What stood in the way | Applications |
|---|---:|
| A factory inspection | 197 |
| How the drug is made | 115 |
| Safety | 80 |
| Not shown to work well enough | 77 |
| How a trial was run | 59 |
| Not shown to match an earlier drug or dose | 48 |
| The device that gives the drug | 40 |
| Animal and laboratory studies | 34 |
| Patents and legal rules | 13 |
| The label or the name | 7 |

### 2026

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 14, 2026 | [relutrigine](https://newscience.ac/complete-response-letters/relutrigine) | Praxis Precision Medicines | not shown to work well enough; how a trial was run | not approved so far |
| Dec 7, 2026 | [fulvestrant](https://newscience.ac/complete-response-letters/fulvestrant) | Eagle Pharmaceuticals | a factory inspection | not approved so far |
| Nov 25, 2026 | [saroglitazar](https://newscience.ac/complete-response-letters/saroglitazar) | Zydus Therapeutics | a factory inspection | not approved so far |
| Nov 23, 2026 | [abacavir, lamivudine, lopinavir, and ritonavir](https://newscience.ac/complete-response-letters/abacavir-lamivudine-lopinavir-and-ritonavir) | Cipla | a factory inspection; how the drug is made | not approved so far |
| Nov 20, 2026 | [deramiocel](https://newscience.ac/complete-response-letters/deramiocel) | Capricor | not shown to work well enough; how a trial was run | not approved so far |
| Nov 13, 2026 | [ivonescimab](https://newscience.ac/complete-response-letters/ivonescimab) | Summit Therapeutics | not shown to work well enough; safety; how a trial was run | not approved so far |
| Oct 19, 2026 | [hydrocortisone acetate](https://newscience.ac/complete-response-letters/hydrocortisone-acetate) | Cristcot HCA | not shown to work well enough; how a trial was run; not shown to match an earlier drug or dose | not approved so far |
| Sep 9, 2026 | [condoliase](https://newscience.ac/complete-response-letters/condoliase) | Seikagaku | a factory inspection | not approved so far |
| Aug 18, 2026 | [dasatinib](https://newscience.ac/complete-response-letters/dasatinib) | Xspray Pharma | a factory inspection; safety | not approved so far |
| Aug 18, 2026 | [aflibercept (SCD411)](https://newscience.ac/complete-response-letters/aflibercept-scd411) | SamChunDang Pharm | a factory inspection | not approved so far |
| Aug 7, 2026 | [lutetium Lu 177 edotreotide](https://newscience.ac/complete-response-letters/lutetium-lu-177-edotreotide) | ITM Solucin | a factory inspection | not approved so far |
| Jul 29, 2026 | [Glycophos (sodium glycerophosphate)](https://newscience.ac/complete-response-letters/glycophos-sodium-glycerophosphate) | Fresenius Kabi | not shown to work well enough | approved for another use or form |
| Jul 21, 2026 | [glycopyrrolate](https://newscience.ac/complete-response-letters/glycopyrrolate) | Apiject Systems | the device that gives the drug | not approved so far |
| Jul 9, 2026 | [rivoceranib](https://newscience.ac/complete-response-letters/rivoceranib) | Elevar Therapeutics | not shown to work well enough; how a trial was run; a factory inspection | not approved so far |
| Jul 9, 2026 | [camrelizumab (SHR-1210)](https://newscience.ac/complete-response-letters/camrelizumab-shr-1210) | Jiangsu Hengrui Pharmaceuticals | a factory inspection; how a trial was run; not shown to work well enough | not approved so far |
| Jul 2, 2026 | [manganese chloride tetrahydrate](https://newscience.ac/complete-response-letters/manganese-chloride-tetrahydrate) | Ascelia Pharma | not shown to work well enough; how a trial was run | not approved so far |
| Jun 29, 2026 | [relabotulinumtoxinA](https://newscience.ac/complete-response-letters/relabotulinumtoxina) | Ipsen Biopharm | the label or the name; a factory inspection | not approved so far |
| Jun 29, 2026 | [oxylanthanum carbonate](https://newscience.ac/complete-response-letters/oxylanthanum-carbonate) | Unicycive Therapeutics | a factory inspection | not approved so far |
| Jun 26, 2026 | [sirolimus and pegadricase](https://newscience.ac/complete-response-letters/sirolimus-and-pegadricase) | Swedish Orphan Biovitrum | a factory inspection | not approved so far |
| Jun 26, 2026 | [gallium ga edotreotide](https://newscience.ac/complete-response-letters/gallium-ga-edotreotide) | Evergreen Theragnostics | a factory inspection | not approved so far |
| Jun 23, 2026 | [trastuzumab (TX05)](https://newscience.ac/complete-response-letters/trastuzumab-tx05) | Tanvex BioPharma | a factory inspection | not approved so far |
| Jun 20, 2026 | [cytisinicline](https://newscience.ac/complete-response-letters/cytisinicline) | Achieve Life Sciences | a factory inspection | not approved so far |
| Jun 17, 2026 | [Axycis (cisplatin)](https://newscience.ac/complete-response-letters/axycis-cisplatin) | Avyxa Holdings | a factory inspection | approved Oct 29, 2026 |
| Jun 15, 2026 | [oxybate](https://newscience.ac/complete-response-letters/oxybate) | Tris Pharma | not shown to match an earlier drug or dose | not approved so far |
| Jun 10, 2026 | [octreotide hydrochloride](https://newscience.ac/complete-response-letters/octreotide-hydrochloride) | Bridge Regulatory Affairs | a factory inspection | not approved so far |
| Jun 4, 2026 | [nilotinib](https://newscience.ac/complete-response-letters/nilotinib-xspray-pharma) | Xspray Pharma | not shown to match an earlier drug or dose; a factory inspection | not approved so far |
| May 29, 2026 | [dexmethylphenidate hydrochloride](https://newscience.ac/complete-response-letters/dexmethylphenidate-hydrochloride) | Cingulate Therapeutics | a factory inspection | not approved so far |
| May 15, 2026 | [brimonidine tartrate](https://newscience.ac/complete-response-letters/brimonidine-tartrate) | Ocuvex Therapeutics | a factory inspection | not approved so far |
| Apr 23, 2026 | [Exummant (nimodipine)](https://newscience.ac/complete-response-letters/exummant-nimodipine) | Grace Therapeutics | a factory inspection | not approved so far |
| Apr 22, 2026 | [trenibotulinumtoxinE (AGN-151586)](https://newscience.ac/complete-response-letters/trenibotulinumtoxine-agn-151586) | AbbVie | a factory inspection | not approved so far |
| Apr 10, 2026 | [zirconium Zr 89 girentuximab (TLX250)](https://newscience.ac/complete-response-letters/zirconium-zr-89-girentuximab-tlx250) | Telix Pharmaceuticals | not shown to match an earlier drug or dose; a factory inspection | not approved so far |
| Apr 10, 2026 | [Tudriqev (vusolimogene oderparepvec)](https://newscience.ac/complete-response-letters/vusolimogene-oderparepvec) | Replimune | not shown to work well enough; how a trial was run | approved Aug 6, 2026 |
| Mar 16, 2026 | [reproxalap](https://newscience.ac/complete-response-letters/reproxalap) | Aldeyra Therapeutics | not shown to work well enough; how a trial was run | not approved so far |
| Mar 5, 2026 | [valacyclovir](https://newscience.ac/complete-response-letters/valacyclovir) | Rosemont Pharmaceuticals Holdings | a factory inspection | not approved so far |
| Feb 27, 2026 | [follitropin delta (FE 999049)](https://newscience.ac/complete-response-letters/follitropin-delta-fe-999049) | Ferring Pharmaceuticals | a factory inspection | not approved so far |
| Feb 27, 2026 | [amino acids with electrolytes, dextrose and lipid](https://newscience.ac/complete-response-letters/amino-acids-with-electrolytes-dextrose-and-lipid) | Fresenius Kabi | animal and laboratory studies; the label or the name | not approved so far |
| Feb 27, 2026 | [amino acids, dextrose and lipid](https://newscience.ac/complete-response-letters/amino-acids-dextrose-and-lipid) | Fresenius Kabi | animal and laboratory studies; how the drug is made; the label or the name | not approved so far |
| Feb 26, 2026 | [insulin aspart](https://newscience.ac/complete-response-letters/insulin-aspart-amphastar-pharmaceuticals) | Amphastar Pharmaceuticals | not shown to match an earlier drug or dose; a factory inspection | not approved so far |
| Feb 13, 2026 | [bitopertin](https://newscience.ac/complete-response-letters/bitopertin) | Disc Medicine | not shown to work well enough | not approved so far |
| Feb 7, 2026 | [clemidsogene lanparvovec](https://newscience.ac/complete-response-letters/clemidsogene-lanparvovec) | Regenxbio | not shown to work well enough; how a trial was run | not approved so far |
| Jan 30, 2026 | [dibutepinephrine](https://newscience.ac/complete-response-letters/dibutepinephrine) | Aquestive Therapeutics | the device that gives the drug; safety | not approved so far |
| Jan 28, 2026 | [relacorilant](https://newscience.ac/complete-response-letters/relacorilant) | Corcept Therapeutics | not shown to work well enough; how a trial was run; safety | not approved so far |
| Jan 9, 2026 | [Ebvallo (tabelecleucel)](https://newscience.ac/complete-response-letters/ebvallo-tabelecleucel) | Pierre Fabre Pharmaceuticals | a factory inspection; how a trial was run; not shown to work well enough | not approved so far |

### 2025

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 30, 2025 | [Sybdensi (denosumab)](https://newscience.ac/complete-response-letters/sybdensi-denosumab) | Dr. Reddy’s Laboratories | a factory inspection | approved Dec 4, 2026 |
| Dec 30, 2025 | [Lytenava (bevacizumab)](https://newscience.ac/complete-response-letters/lytenava-bevacizumab) | Outlook Therapeutics | not shown to work well enough | approved Jul 24, 2026 |
| Dec 23, 2025 | [tolebrutinib](https://newscience.ac/complete-response-letters/tolebrutinib) | Genzyme | safety; not shown to work well enough; how a trial was run | not approved so far |
| Dec 22, 2025 | [the drug in NDA 220184](https://newscience.ac/complete-response-letters/nda-220184) | MedicaSafe | safety | not approved so far |
| Dec 17, 2025 | [phenylephrine hydrochloride](https://newscience.ac/complete-response-letters/phenylephrine-hydrochloride-inforlife) | InfoRLife | how the drug is made | approved Nov 16, 2026 |
| Dec 16, 2025 | [Exdensur (depemokimab)](https://newscience.ac/complete-response-letters/exdensur-depemokimab) | GlaxoSmithKline | not shown to work well enough; how a trial was run | approved for another use or form |
| Dec 12, 2025 | [Lerochol (lerodalcibep)](https://newscience.ac/complete-response-letters/lerochol-lerodalcibep) | LIB Therapeutics | not shown to work well enough; how a trial was run | approved for another use or form |
| Dec 9, 2025 | [trastuzumab (EG12014)](https://newscience.ac/complete-response-letters/trastuzumab-eg12014) | Sandoz | a factory inspection | not approved so far |
| Nov 26, 2025 | [Gomosdi Vici (golimumab)](https://newscience.ac/complete-response-letters/gomosdi-vici-golimumab) | Alvotech | a factory inspection | approved Dec 4, 2026 |
| Nov 24, 2025 | [Jyelei (aflibercept)](https://newscience.ac/complete-response-letters/jyelei-aflibercept) | Alvotech | a factory inspection | approved Dec 3, 2026 |
| Nov 6, 2025 | [bendamustine hydrochloride](https://newscience.ac/complete-response-letters/bendamustine-hydrochloride-accord-healthcare) | Accord Healthcare | a factory inspection | not approved so far |
| Nov 4, 2025 | [troriluzole](https://newscience.ac/complete-response-letters/troriluzole) | Biohaven Therapeutics | not shown to work well enough; how a trial was run | not approved so far |
| Oct 31, 2025 | [Gomosdi (golimumab)](https://newscience.ac/complete-response-letters/gomosdi-golimumab) | Alvotech | a factory inspection | approved Dec 4, 2026 |
| Oct 23, 2025 | [Blenrep (belantamab mafodotin)](https://newscience.ac/complete-response-letters/blenrep-belantamab-mafodotin) | GlaxoSmithKline | safety; not shown to work well enough | approved for another use or form |
| Oct 23, 2025 | [Aukontals (edaravone)](https://newscience.ac/complete-response-letters/aukontals-edaravone) | Shanghai Auzone Biological Technology | animal and laboratory studies; how the drug is made | not approved so far |
| Oct 22, 2025 | [atropine sulfate](https://newscience.ac/complete-response-letters/atropine-sulfate-sydnexis) | Sydnexis | not shown to work well enough; how a trial was run | not approved so far |
| Oct 21, 2025 | [Engolce (carbidopa and levodopa)](https://newscience.ac/complete-response-letters/engolce-carbidopa-and-levodopa) | NeuroDerm | not shown to match an earlier drug or dose; safety; a factory inspection | not approved so far |
| Oct 16, 2025 | [Zimrixby (rituximab)](https://newscience.ac/complete-response-letters/zimrixby-rituximab) | Dr. Reddy’s Laboratories | a factory inspection | approved Jul 31, 2026 |
| Oct 10, 2025 | [Saphnelo (anifrolumab)](https://newscience.ac/complete-response-letters/saphnelo-anifrolumab) | AstraZeneca Pharmaceuticals | how a trial was run | approved Apr 24, 2026 |
| Sep 30, 2025 | [Zycubo (copper histidinate)](https://newscience.ac/complete-response-letters/zycubo-copper-histidinate) | Sentynl Therapeutics | a factory inspection | approved Jan 12, 2026 |
| Sep 22, 2025 | [Spinraza (nusinersen)](https://newscience.ac/complete-response-letters/spinraza-nusinersen) | Biogen | animal and laboratory studies; how the drug is made | approved for another use or form |
| Sep 22, 2025 | [Isembyld (apitegromab)](https://newscience.ac/complete-response-letters/isembyld-apitegromab) | Scholar Rock | a factory inspection | approved Sep 11, 2026 |
| Aug 27, 2025 | [Kindosys (sodium dichloroacetate)](https://newscience.ac/complete-response-letters/kindosys-sodium-dichloroacetate) | Saol International Development | not shown to work well enough; safety | approved Dec 11, 2026 |
| Aug 27, 2025 | [atropine sulfate](https://newscience.ac/complete-response-letters/atropine-sulfate-vyluma) | Vyluma | not shown to work well enough; how a trial was run; a factory inspection | not approved so far |
| Aug 18, 2025 | [vatiquinone](https://newscience.ac/complete-response-letters/vatiquinone) | PTC Therapeutics | not shown to work well enough; how a trial was run; animal and laboratory studies | not approved so far |
| Aug 6, 2025 | [Loargys (pegzilarginase)](https://newscience.ac/complete-response-letters/loargys-pegzilarginase) | Immedica Pharma | not shown to work well enough; safety | approved Feb 23, 2026 |
| Aug 5, 2025 | [Ennumo (pegfilgrastim)](https://newscience.ac/complete-response-letters/ennumo-pegfilgrastim) | Accord BioPharma | a factory inspection | approved May 7, 2026 |
| Jul 30, 2025 | [Ponlimsi (denosumab)](https://newscience.ac/complete-response-letters/ponlimsi-denosumab) | Teva Pharmaceuticals | a factory inspection | approved Mar 27, 2026 |
| Jul 30, 2025 | [odronextamab](https://newscience.ac/complete-response-letters/odronextamab) | Regeneron Pharmaceuticals | how a trial was run; a factory inspection | not approved so far |
| Jul 30, 2025 | [irinotecan liposome](https://newscience.ac/complete-response-letters/irinotecan-liposome) | Conjupro Biotherapeutics | a factory inspection; how a trial was run | not approved so far |
| Jul 28, 2025 | [Atazanavir Sulfate; Ritonavir (atazanavir sulfate and ritonavir)](https://newscience.ac/complete-response-letters/atazanavir-sulfate-ritonavir-atazanavir-sulfate-and-ritonavir) | Avet Pharmaceuticals (Heritage) | not shown to match an earlier drug or dose; a factory inspection | not approved so far |
| Jul 7, 2025 | [Fayuvi (rebisufligene etisparvovec)](https://newscience.ac/complete-response-letters/fayuvi-rebisufligene-etisparvovec) | Ultragenyx Pharmaceutical | a factory inspection | approved Sep 17, 2026 |
| Jun 26, 2025 | [Filkri (filgrastim)](https://newscience.ac/complete-response-letters/filkri-filgrastim) | Accord BioPharma | a factory inspection | approved Jan 15, 2026 |
| Jun 25, 2025 | [nilotinib](https://newscience.ac/complete-response-letters/nilotinib-sun-pharmaceutical-industries) | Sun Pharmaceutical Industries | a factory inspection | not approved so far |
| Jun 2, 2025 | [soybean oil](https://newscience.ac/complete-response-letters/soybean-oil) | ResQ Pharma | not shown to match an earlier drug or dose; the device that gives the drug | not approved so far |
| May 29, 2025 | [dienogest and ethinyl estradiol](https://newscience.ac/complete-response-letters/dienogest-and-ethinyl-estradiol) | Chemo Research | safety | not approved so far |
| May 15, 2025 | [Forzinity (elamipretide)](https://newscience.ac/complete-response-letters/forzinity-elamipretide) | Stealth BioTherapeutics | not shown to work well enough; how a trial was run; a factory inspection | approved Sep 19, 2025 |
| Apr 25, 2025 | [Pixclara (floretyrosine F 18)](https://newscience.ac/complete-response-letters/pixclara-floretyrosine-f-18) | Telix Pharmaceuticals | not shown to work well enough; how a trial was run | approved Sep 11, 2026 |
| Apr 25, 2025 | [floretyrosine F 18](https://newscience.ac/complete-response-letters/floretyrosine-f-18) | University of California San Francisco | not shown to work well enough; how a trial was run | not approved so far |
| Apr 2, 2025 | [phenylephrine hydrochloride](https://newscience.ac/complete-response-letters/phenylephrine-hydrochloride-amneal-eu) | Amneal EU | animal and laboratory studies; how the drug is made; a factory inspection | not approved so far |
| Mar 27, 2025 | [Cardamyst (etripamil)](https://newscience.ac/complete-response-letters/cardamyst-etripamil) | Milestone Pharmaceuticals | a factory inspection | approved Dec 12, 2025 |
| Mar 26, 2025 | [Eydenzelt (aflibercept)](https://newscience.ac/complete-response-letters/eydenzelt-aflibercept) | Celltrion | a factory inspection | approved Oct 2, 2025 |
| Mar 13, 2025 | [Jubereq (denosumab)](https://newscience.ac/complete-response-letters/jubereq-denosumab) | Accord BioPharma | a factory inspection | approved Oct 29, 2025 |
| Mar 10, 2025 | [darunavir and ritonavir](https://newscience.ac/complete-response-letters/darunavir-and-ritonavir) | Laurus Generics | how the drug is made | not approved so far |
| Jan 31, 2025 | [the drug in BLA 761290](https://newscience.ac/complete-response-letters/bla-761290) | SFJ Pharmaceuticals | a factory inspection | not approved so far |
| Jan 17, 2025 | [diazepam](https://newscience.ac/complete-response-letters/diazepam) | Hospira | the label or the name | not approved so far |
| Jan 3, 2025 | [Subvenite (lamotrigine)](https://newscience.ac/complete-response-letters/subvenite-lamotrigine) | OWP Pharmaceuticals | how the drug is made | approved Sep 16, 2025 |

### 2024

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 20, 2024 | [sotagliflozin](https://newscience.ac/complete-response-letters/sotagliflozin) | Lexicon Pharmaceuticals | safety; not shown to work well enough | not approved so far |
| Dec 19, 2024 | [glepaglutide](https://newscience.ac/complete-response-letters/glepaglutide) | Zealand Pharma | not shown to work well enough; safety; how a trial was run; a factory inspection | not approved so far |
| Dec 13, 2024 | [Rybrevant Faspro (amivantamab and hyaluronidase)](https://newscience.ac/complete-response-letters/rybrevant-faspro-amivantamab-and-hyaluronidase) | Janssen Biotech | a factory inspection | approved Dec 17, 2025 |
| Dec 11, 2024 | [Contepo (fosfomycin)](https://newscience.ac/complete-response-letters/contepo-fosfomycin) | Meitheal Pharmaceuticals | a factory inspection | approved Oct 22, 2025 |
| Dec 5, 2024 | [paclitaxel protein-bound particles](https://newscience.ac/complete-response-letters/paclitaxel-protein-bound-particles) | Accord Healthcare | a factory inspection | not approved so far |
| Nov 27, 2024 | [govorestat](https://newscience.ac/complete-response-letters/govorestat) | Applied Therapeutics | not shown to work well enough; how a trial was run | not approved so far |
| Nov 15, 2024 | [Izervay (avacincaptad pegol)](https://newscience.ac/complete-response-letters/izervay-avacincaptad-pegol) | Astellas Pharma | not shown to work well enough | approved for another use or form |
| Nov 14, 2024 | [Armlupeg (pegfilgrastim)](https://newscience.ac/complete-response-letters/armlupeg-pegfilgrastim) | Lupin | a factory inspection | approved Nov 28, 2025 |
| Nov 4, 2024 | [Brynovin (sitagliptin)](https://newscience.ac/complete-response-letters/brynovin-sitagliptin) | Azurity Pharmaceuticals | a factory inspection | approved Jan 16, 2025 |
| Oct 21, 2024 | [naloxone hydrochloride](https://newscience.ac/complete-response-letters/naloxone-hydrochloride-hikma-pharmaceuticals) | Hikma Pharmaceuticals | safety; not shown to match an earlier drug or dose | not approved so far |
| Oct 8, 2024 | [dasiglucagon](https://newscience.ac/complete-response-letters/dasiglucagon) | Zealand Pharma | a factory inspection | not approved so far |
| Oct 7, 2024 | [Andembry (garadacimab)](https://newscience.ac/complete-response-letters/andembry-garadacimab) | CSL Behring | how the drug is made; a factory inspection | approved Jun 16, 2025 |
| Sep 30, 2024 | [Steqeyma (ustekinumab)](https://newscience.ac/complete-response-letters/steqeyma-ustekinumab) | Celltrion | how the drug is made | approved Dec 17, 2024 |
| Aug 20, 2024 | [Lynozyfic (linvoseltamab)](https://newscience.ac/complete-response-letters/lynozyfic-linvoseltamab) | Regeneron Pharmaceuticals | a factory inspection | approved Jul 2, 2025 |
| Aug 19, 2024 | [Arbli (losartan potassium)](https://newscience.ac/complete-response-letters/arbli-losartan-potassium) | Scienture | how the drug is made | approved Mar 13, 2025 |
| Aug 16, 2024 | [hydrocortisone sodium phosphate](https://newscience.ac/complete-response-letters/hydrocortisone-sodium-phosphate) | Antares Pharma | a factory inspection | not approved so far |
| Aug 8, 2024 | [midomafetamine](https://newscience.ac/complete-response-letters/midomafetamine) | Lykos Therapeutics | not shown to work well enough; how a trial was run; safety | not approved so far |
| Jul 26, 2024 | [Mucinex 12HR Cold & Fever Multi-symptom (naproxen sodium, dextromethorphan hydrobromide and guaifenesin)](https://newscience.ac/complete-response-letters/mucinex-12hr-cold-fever-multi-symptom-naproxen-sodium-dextromethorphan) | RB Health | not shown to work well enough; not shown to match an earlier drug or dose | approved Dec 22, 2025 |
| Jul 15, 2024 | [naloxone hydrochloride](https://newscience.ac/complete-response-letters/naloxone-hydrochloride-orexo) | Orexo | the device that gives the drug | not approved so far |
| Jul 11, 2024 | [Bondlido (lidocaine)](https://newscience.ac/complete-response-letters/bondlido-lidocaine) | MEDRx | animal and laboratory studies | approved Sep 24, 2025 |
| Jul 10, 2024 | [Awiqli Flextouch (insulin icodec)](https://newscience.ac/complete-response-letters/awiqli-flextouch-insulin-icodec) | Novo Nordisk | safety; not shown to work well enough; a factory inspection | approved Mar 26, 2026 |
| Jun 26, 2024 | [patritumab deruxtecan](https://newscience.ac/complete-response-letters/patritumab-deruxtecan) | Daiichi Sankyo | a factory inspection | not approved so far |
| Jun 18, 2024 | [Vyalev (foscarbidopa and foslevodopa)](https://newscience.ac/complete-response-letters/vyalev-foscarbidopa-and-foslevodopa) | AbbVie | the device that gives the drug; safety; how the drug is made; a factory inspection | approved Oct 16, 2024 |
| Jun 14, 2024 | [Kresladi (marnetegragene autotemcel)](https://newscience.ac/complete-response-letters/kresladi-marnetegragene-autotemcel) | Rocket Pharmaceuticals | how the drug is made | approved Mar 26, 2026 |
| Jun 14, 2024 | [Cavhanza (nilotinib)](https://newscience.ac/complete-response-letters/cavhanza-nilotinib) | Nanocopoeia | not shown to match an earlier drug or dose; safety; a factory inspection | approved May 29, 2026 |
| Jun 13, 2024 | [naproxen sodium](https://newscience.ac/complete-response-letters/naproxen-sodium) | Bayer HealthCare | a factory inspection | not approved so far |
| Jun 12, 2024 | [Lopressor (metoprolol)](https://newscience.ac/complete-response-letters/lopressor-metoprolol) | XTM Consulting | how the drug is made | approved Aug 28, 2025 |
| Apr 19, 2024 | [Lucamzi (ranibizumab)](https://newscience.ac/complete-response-letters/lucamzi-ranibizumab) | Xbrane Biopharma | a factory inspection | approved Oct 27, 2026 |
| Apr 16, 2024 | [Zevaskyn (prademagene zamikeracel)](https://newscience.ac/complete-response-letters/zevaskyn-prademagene-zamikeracel) | Abeona Therapeutics | how the drug is made; a factory inspection | approved Apr 28, 2025 |
| Apr 12, 2024 | [insulin aspart](https://newscience.ac/complete-response-letters/insulin-aspart-gan-lee-pharmaceuticals) | Gan & Lee Pharmaceuticals | a factory inspection | not approved so far |
| Mar 29, 2024 | [Ontralfy (tizanidine)](https://newscience.ac/complete-response-letters/ontralfy-tizanidine) | Fidelity BioPharma | animal and laboratory studies | approved Dec 12, 2024 |
| Mar 29, 2024 | [the drug in NDA 218224](https://newscience.ac/complete-response-letters/nda-218224) | Baxter Healthcare | the label or the name | not approved so far |
| Mar 26, 2024 | [insulin lispro](https://newscience.ac/complete-response-letters/insulin-lispro) | Gan & Lee Pharmaceuticals | a factory inspection | not approved so far |
| Mar 8, 2024 | [GA Depot (glatiramer acetate)](https://newscience.ac/complete-response-letters/ga-depot-glatiramer-acetate) | Mapi Pharma | how a trial was run; not shown to work well enough; safety; not shown to match an earlier drug or dose; a factory inspection | not approved so far |
| Mar 7, 2024 | [bendamustine hydrochloride](https://newscience.ac/complete-response-letters/bendamustine-hydrochloride-accord-healthcare-nda-215749) | Accord Healthcare | a factory inspection | not approved so far |
| Feb 26, 2024 | [roluperidone](https://newscience.ac/complete-response-letters/roluperidone) | Minerva Neurosciences | not shown to work well enough; safety | not approved so far |
| Feb 22, 2024 | [cefepime and taniborbactam](https://newscience.ac/complete-response-letters/cefepime-and-taniborbactam) | Venatorx Pharmaceuticals | not shown to match an earlier drug or dose | not approved so far |
| Feb 9, 2024 | [Gvoke Hypopen (glucagon)](https://newscience.ac/complete-response-letters/gvoke-hypopen-glucagon) | Xeris Pharmaceuticals | not shown to match an earlier drug or dose; how the drug is made | approved for another use or form |
| Jan 30, 2024 | [epinephrine](https://newscience.ac/complete-response-letters/epinephrine-accord-healthcare) | Accord Healthcare | a factory inspection | not approved so far |
| Jan 25, 2024 | [scopolamine](https://newscience.ac/complete-response-letters/scopolamine) | Defender Pharmaceuticals | the device that gives the drug; safety | not approved so far |
| Jan 25, 2024 | [Scomara (sirolimus)](https://newscience.ac/complete-response-letters/scomara-sirolimus) | AFT Pharmaceuticals | a factory inspection | not approved so far |
| Jan 23, 2024 | [phenobarbital sodium](https://newscience.ac/complete-response-letters/phenobarbital-sodium) | Hikma Pharmaceuticals | not shown to work well enough; safety; how a trial was run; patents and legal rules; a factory inspection | not approved so far |
| Jan 19, 2024 | [penpulimab](https://newscience.ac/complete-response-letters/penpulimab) | Akeso Biopharma | not shown to work well enough; how the drug is made; a factory inspection | approved Apr 23, 2025 |
| Jan 17, 2024 | [bendamustine](https://newscience.ac/complete-response-letters/bendamustine) | BendaRx | not shown to match an earlier drug or dose | not approved so far |
| Jan 12, 2024 | [Lasix Onyu (furosemide)](https://newscience.ac/complete-response-letters/lasix-onyu-furosemide) | SQ Innovation | how the drug is made; the device that gives the drug | approved Oct 7, 2025 |
| Jan 4, 2024 | [Vyloy (zolbetuximab)](https://newscience.ac/complete-response-letters/vyloy-zolbetuximab) | Astellas Pharma | a factory inspection | approved Oct 18, 2024 |

### 2023

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 18, 2023 | [Paragard T 380A (copper)](https://newscience.ac/complete-response-letters/paragard-t-380a-copper) | CooperSurgical | a factory inspection | approved for another use or form |
| Dec 15, 2023 | [Unloxcyt (cosibelimab)](https://newscience.ac/complete-response-letters/unloxcyt-cosibelimab) | Checkpoint Therapeutics | a factory inspection; how the drug is made | approved Dec 13, 2024 |
| Oct 11, 2023 | [Selarsdi (ustekinumab)](https://newscience.ac/complete-response-letters/selarsdi-ustekinumab) | Alvotech | a factory inspection | approved Apr 16, 2024 |
| Sep 28, 2023 | [Ebglyss (lebrikizumab)](https://newscience.ac/complete-response-letters/ebglyss-lebrikizumab) | Eli Lilly | a factory inspection; how the drug is made | approved Sep 13, 2024 |
| Sep 22, 2023 | [Sofdra (sofpironium bromide)](https://newscience.ac/complete-response-letters/sofdra-sofpironium-bromide) | Botanix SB | the device that gives the drug; safety | approved Jun 18, 2024 |
| Sep 19, 2023 | [Neffy (epinephrine)](https://newscience.ac/complete-response-letters/neffy-epinephrine) | ARS Pharmaceuticals | not shown to work well enough; how the drug is made | approved Aug 9, 2024 |
| Aug 1, 2023 | [Ryoncil (remestemcel-l)](https://newscience.ac/complete-response-letters/ryoncil-remestemcel-l) | Mesoblast | not shown to work well enough; how the drug is made; how a trial was run | approved Dec 18, 2024 |
| Aug 1, 2023 | [bortezomib](https://newscience.ac/complete-response-letters/bortezomib-shilpa-medicare) | Shilpa Medicare | safety; not shown to match an earlier drug or dose; how the drug is made; a factory inspection | approved Aug 26, 2024 |
| Jul 28, 2023 | [Lymphir (denileukin diftitox)](https://newscience.ac/complete-response-letters/lymphir-denileukin-diftitox) | Citius Pharmaceuticals | a factory inspection | approved Aug 7, 2024 |
| Jul 27, 2023 | [Risvan (risperidone)](https://newscience.ac/complete-response-letters/risvan-risperidone) | Laboratorios Farmacéuticos ROVI | the device that gives the drug; a factory inspection; how the drug is made; safety | approved Mar 29, 2024 |
| Jun 30, 2023 | [Crexont (carbidopa and levodopa)](https://newscience.ac/complete-response-letters/crexont-carbidopa-and-levodopa) | Impax Laboratories | not shown to match an earlier drug or dose; safety | approved Aug 7, 2024 |
| Jun 28, 2023 | [Simlandi (adalimumab)](https://newscience.ac/complete-response-letters/simlandi-adalimumab) | Alvotech | a factory inspection | approved Feb 23, 2024 |
| Jun 27, 2023 | [Eylea HD (aflibercept)](https://newscience.ac/complete-response-letters/eylea-hd-aflibercept) | Regeneron Pharmaceuticals | how the drug is made; a factory inspection | approved Aug 18, 2023 |
| May 31, 2023 | [Tyenne (tocilizumab)](https://newscience.ac/complete-response-letters/tyenne-tocilizumab) | Fresenius Kabi | a factory inspection | approved Mar 5, 2024 |
| May 31, 2023 | [Rapiblyk (landiolol)](https://newscience.ac/complete-response-letters/rapiblyk-landiolol) | AOP Orphan Pharmaceuticals | the label or the name | approved Nov 22, 2024 |
| May 5, 2023 | [Legubeti (acetylcysteine)](https://newscience.ac/complete-response-letters/legubeti-acetylcysteine) | Galephar Pharmaceutical Research | safety; patents and legal rules | approved Feb 13, 2024 |
| Apr 28, 2023 | [Yorvipath (palopegteriparatide)](https://newscience.ac/complete-response-letters/yorvipath-palopegteriparatide) | Ascendis Pharma Bone Diseases | how the drug is made; safety; the device that gives the drug; how a trial was run | approved Aug 9, 2024 |
| Apr 24, 2023 | [Alhemo (concizumab)](https://newscience.ac/complete-response-letters/alhemo-concizumab) | Novo Nordisk | not shown to work well enough; how the drug is made; a factory inspection | approved Dec 20, 2024 |
| Apr 12, 2023 | [Letybo (letibotulinumtoxinA)](https://newscience.ac/complete-response-letters/letybo-letibotulinumtoxina) | Hugel | a factory inspection | approved Feb 29, 2024 |
| Mar 30, 2023 | [Omvoh (mirikizumab)](https://newscience.ac/complete-response-letters/omvoh-mirikizumab) | Eli Lilly | a factory inspection | approved Oct 26, 2023 |
| Mar 3, 2023 | [Zituvio (sitagliptin)](https://newscience.ac/complete-response-letters/zituvio-sitagliptin) | Zydus Worldwide DMCC | how the drug is made | approved Oct 18, 2023 |
| Feb 14, 2023 | [Nypozi (filgrastim)](https://newscience.ac/complete-response-letters/nypozi-filgrastim) | Tanvex BioPharma | a factory inspection; not shown to match an earlier drug or dose; animal and laboratory studies; how the drug is made | approved Jun 28, 2024 |
| Feb 7, 2023 | [Voquezna (vonoprazan)](https://newscience.ac/complete-response-letters/voquezna-vonoprazan) | Phathom Pharmaceuticals | how the drug is made | approved Nov 1, 2023 |
| Jan 20, 2023 | [Regenecyte (hematopoietic progenitor cells, cord blood)](https://newscience.ac/complete-response-letters/regenecyte-hematopoietic-progenitor-cells-cord-blood) | StemCyte | how the drug is made; a factory inspection | approved Nov 20, 2024 |
| Jan 18, 2023 | [Kisunla (donanemab)](https://newscience.ac/complete-response-letters/kisunla-donanemab) | Eli Lilly | safety | approved Jul 2, 2024 |
| Jan 13, 2023 | [zolpidem tartrate](https://newscience.ac/complete-response-letters/zolpidem-tartrate) | Almatica Pharma | how the drug is made | approved May 9, 2023 |
| Jan 13, 2023 | [Abacavir Sulfate And Lamivudine (abacavir and lamivudine)](https://newscience.ac/complete-response-letters/abacavir-sulfate-and-lamivudine-abacavir-and-lamivudine) | Mylan Pharmaceuticals | a factory inspection | approved Dec 22, 2023 |
| Jan 6, 2023 | [Myhibbin (mycophenolate mofetil)](https://newscience.ac/complete-response-letters/myhibbin-mycophenolate-mofetil) | Liqmeds Worldwide | safety | approved May 1, 2024 |

### 2022

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 23, 2022 | [Sohonos (palovarotene)](https://newscience.ac/complete-response-letters/sohonos-palovarotene) | Ipsen Biopharmaceuticals | not shown to work well enough; how a trial was run; safety | approved Aug 16, 2023 |
| Nov 23, 2022 | [Yuflyma (adalimumab)](https://newscience.ac/complete-response-letters/yuflyma-adalimumab) | Celltrion | a factory inspection | approved May 23, 2023 |
| Oct 19, 2022 | [Focinvez (fosaprepitant)](https://newscience.ac/complete-response-letters/focinvez-fosaprepitant) | Spes Pharmaceuticals | a factory inspection | approved Aug 22, 2023 |
| Aug 4, 2022 | [Defencath (taurolidine and heparin)](https://newscience.ac/complete-response-letters/defencath-taurolidine-and-heparin) | CorMedix | a factory inspection; how the drug is made | approved Nov 15, 2023 |
| Jun 30, 2022 | [Combogesic IV (acetaminophen and ibuprofen)](https://newscience.ac/complete-response-letters/combogesic-iv-acetaminophen-and-ibuprofen) | AFT Pharmaceuticals | animal and laboratory studies | approved Oct 17, 2023 |
| Jun 15, 2022 | [Olpruva (sodium phenylbutyrate)](https://newscience.ac/complete-response-letters/olpruva-sodium-phenylbutyrate) | Acer Therapeutics | a factory inspection | approved Dec 22, 2022 |
| Jun 6, 2022 | [Suflave (polyethylene glycol 3350, sodium sulfate, potassium chloride, magnesium sulfate, and sodium chloride)](https://newscience.ac/complete-response-letters/suflave-polyethylene-glycol-3350-sodium-sulfate-potassium-chloride-mag) | Braintree Laboratories | a factory inspection | approved Jun 15, 2023 |
| May 23, 2022 | [Ycanth (cantharidin)](https://newscience.ac/complete-response-letters/ycanth-cantharidin) | Verrica Pharmaceuticals | safety; the device that gives the drug; how the drug is made; a factory inspection | approved Jul 21, 2023 |
| May 12, 2022 | [Bimzelx (bimekizumab)](https://newscience.ac/complete-response-letters/bimzelx-bimekizumab) | UCB | a factory inspection | approved Oct 17, 2023 |
| Apr 29, 2022 | [Loqtorzi (toripalimab)](https://newscience.ac/complete-response-letters/loqtorzi-toripalimab) | Coherus BioSciences | how the drug is made; a factory inspection; how a trial was run | approved Oct 27, 2023 |
| Apr 28, 2022 | [Liqrev (sildenafil)](https://newscience.ac/complete-response-letters/liqrev-sildenafil) | CMP Development | a factory inspection | approved Apr 28, 2023 |
| Apr 18, 2022 | [Frindovyx (cyclophosphamide)](https://newscience.ac/complete-response-letters/frindovyx-cyclophosphamide) | Dr. Reddy’s Laboratories | a factory inspection | approved Jun 7, 2023 |
| Apr 15, 2022 | [Uzedy (risperidone)](https://newscience.ac/complete-response-letters/uzedy-risperidone) | Teva Neuroscience | how a trial was run; not shown to work well enough; safety | approved Apr 28, 2023 |
| Apr 14, 2022 | [pemetrexed](https://newscience.ac/complete-response-letters/pemetrexed-shilpa-medicare) | Shilpa Medicare | a factory inspection; how the drug is made; not shown to match an earlier drug or dose | approved May 22, 2023 |
| Mar 29, 2022 | [Vafseo (vadadustat)](https://newscience.ac/complete-response-letters/vafseo-vadadustat) | Akebia Therapeutics | safety | approved Mar 27, 2024 |
| Feb 28, 2022 | [Sunlenca (lenacapavir)](https://newscience.ac/complete-response-letters/sunlenca-lenacapavir-gilead-sciences-nda-215973) | Gilead Sciences | how the drug is made | approved Dec 22, 2022 |
| Feb 28, 2022 | [Sunlenca (lenacapavir)](https://newscience.ac/complete-response-letters/sunlenca-lenacapavir-gilead-sciences) | Gilead Sciences | how the drug is made | approved Dec 22, 2022 |
| Feb 26, 2022 | [Filsuvez (birch triterpenes)](https://newscience.ac/complete-response-letters/filsuvez-birch-triterpenes) | Amryt Pharmaceuticals | not shown to work well enough; how a trial was run | approved Dec 18, 2023 |
| Feb 25, 2022 | [Alyglo (immune globulin intravenous, human)](https://newscience.ac/complete-response-letters/alyglo-immune-globulin-intravenous-human) | Green Cross | a factory inspection | approved Dec 15, 2023 |
| Feb 18, 2022 | [Terlivaz (terlipressin)](https://newscience.ac/complete-response-letters/terlivaz-terlipressin) | Mallinckrodt Pharmaceuticals Ireland | not shown to work well enough; safety; a factory inspection; how the drug is made | approved Sep 14, 2022 |
| Feb 18, 2022 | [Rykindo (risperidone)](https://newscience.ac/complete-response-letters/rykindo-risperidone) | Shandong Luye Pharmaceutical | safety; not shown to match an earlier drug or dose; how the drug is made; the device that gives the drug; a factory inspection | approved Jan 13, 2023 |
| Jan 21, 2022 | [Ngenla (somatrogon)](https://newscience.ac/complete-response-letters/ngenla-somatrogon) | Pfizer Ireland Pharmaceuticals | safety; a factory inspection | approved Jun 27, 2023 |

### 2021

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 22, 2021 | [Jylamvo (methotrexate)](https://newscience.ac/complete-response-letters/jylamvo-methotrexate) | Therakind | a factory inspection; how the drug is made | approved Nov 29, 2022 |
| Dec 17, 2021 | [Rezvoglar (insulin glargine)](https://newscience.ac/complete-response-letters/rezvoglar-insulin-glargine) | Eli Lilly | patents and legal rules | approved for another use or form |
| Dec 17, 2021 | [Eohilia (budesonide)](https://newscience.ac/complete-response-letters/eohilia-budesonide) | Takeda Pharmaceuticals | not shown to work well enough; how a trial was run | approved Feb 9, 2024 |
| Dec 15, 2021 | [Brixadi (buprenorphine)](https://newscience.ac/complete-response-letters/brixadi-buprenorphine) | Braeburn | safety; not shown to work well enough; animal and laboratory studies; how a trial was run; a factory inspection | approved May 23, 2023 |
| Nov 26, 2021 | [Pedmark (sodium thiosulfate)](https://newscience.ac/complete-response-letters/pedmark-sodium-thiosulfate) | Fennec Pharmaceuticals | how the drug is made; a factory inspection; safety | approved Sep 20, 2022 |
| Nov 19, 2021 | [Avzivi (bevacizumab)](https://newscience.ac/complete-response-letters/avzivi-bevacizumab) | Bio-Thera Solutions | not shown to match an earlier drug or dose; a factory inspection | approved Dec 6, 2023 |
| Nov 9, 2021 | [Omlonti (omidenepag isopropyl)](https://newscience.ac/complete-response-letters/omlonti-omidenepag-isopropyl) | Santen | safety; a factory inspection | approved Sep 22, 2022 |
| Oct 22, 2021 | [Mydcombi (tropicamide and phenylephrine hydrochloride)](https://newscience.ac/complete-response-letters/mydcombi-tropicamide-and-phenylephrine-hydrochloride) | Eyenovia | a factory inspection; the device that gives the drug; how the drug is made | approved May 5, 2023 |
| Oct 22, 2021 | [Kyzatrex (testosterone undecanoate)](https://newscience.ac/complete-response-letters/kyzatrex-testosterone-undecanoate) | Marius Pharmaceuticals | how a trial was run; not shown to work well enough | approved Jul 27, 2022 |
| Oct 15, 2021 | [Yartemlea (narsoplimab)](https://newscience.ac/complete-response-letters/yartemlea-narsoplimab) | Omeros | not shown to work well enough; how a trial was run | approved Dec 23, 2025 |
| Oct 15, 2021 | [Tyvaso Dpi (treprostinil)](https://newscience.ac/complete-response-letters/tyvaso-dpi-treprostinil) | United Therapeutics | a factory inspection | approved May 23, 2022 |
| Oct 14, 2021 | [Daxxify (daxibotulinumtoxinA)](https://newscience.ac/complete-response-letters/daxxify-daxibotulinumtoxina) | Revance Therapeutics | a factory inspection | approved Sep 7, 2022 |
| Oct 5, 2021 | [Xenoview (xenon-129 hyperpolarized)](https://newscience.ac/complete-response-letters/xenoview-xenon-129-hyperpolarized) | Polarean | how the drug is made; a factory inspection; the device that gives the drug | approved Dec 23, 2022 |
| Sep 14, 2021 | [meropenem](https://newscience.ac/complete-response-letters/meropenem) | HQ Specialty Pharma | animal and laboratory studies; how the drug is made | approved Jul 26, 2023 |
| Aug 25, 2021 | [vancomycin hydrochloride](https://newscience.ac/complete-response-letters/vancomycin-hydrochloride) | Zhejiang Novus Pharmaceuticals | how the drug is made; a factory inspection | approved Jan 20, 2023 |
| Aug 18, 2021 | [Lantidra (purified allogeneic islets of Langerhans)](https://newscience.ac/complete-response-letters/lantidra-purified-allogeneic-islets-of-langerhans) | CellTrans | a factory inspection; how the drug is made | approved Jun 28, 2023 |
| Aug 11, 2021 | [Fylnetra (pegfilgrastim)](https://newscience.ac/complete-response-letters/fylnetra-pegfilgrastim) | Kashiv BioSciences | how the drug is made; a factory inspection; the device that gives the drug | approved May 26, 2022 |
| Aug 3, 2021 | [Rolvedon (eflapegrastim)](https://newscience.ac/complete-response-letters/rolvedon-eflapegrastim) | Spectrum Pharmaceuticals | a factory inspection | approved Sep 9, 2022 |
| Aug 2, 2021 | [Releuko (filgrastim)](https://newscience.ac/complete-response-letters/releuko-filgrastim) | Kashiv BioSciences | not shown to match an earlier drug or dose; a factory inspection; how the drug is made | approved Feb 25, 2022 |
| Jul 30, 2021 | [Grafapex (treosulfan)](https://newscience.ac/complete-response-letters/grafapex-treosulfan) | medac | how a trial was run; not shown to work well enough | approved Jan 21, 2025 |
| Jul 28, 2021 | [Xphozah (tenapanor hydrochloride)](https://newscience.ac/complete-response-letters/xphozah-tenapanor-hydrochloride) | Ardelyx | not shown to work well enough | approved Oct 17, 2023 |
| Jul 23, 2021 | [Orlynvah (sulopenem etzadroxil and probenecid)](https://newscience.ac/complete-response-letters/orlynvah-sulopenem-etzadroxil-and-probenecid) | Iterum Therapeutics | not shown to work well enough | approved Oct 25, 2024 |
| Jul 2, 2021 | [Tzield (teplizumab)](https://newscience.ac/complete-response-letters/tzield-teplizumab) | Provention Bio | not shown to match an earlier drug or dose; how the drug is made; a factory inspection | approved Nov 17, 2022 |
| Jun 25, 2021 | [Technegas Kit (technetium tc-99m carbon aerosol)](https://newscience.ac/complete-response-letters/technegas-kit-technetium-tc-99m-carbon-aerosol) | Cyclomedica Australia | how the drug is made; a factory inspection; safety; the device that gives the drug | approved Sep 29, 2023 |
| Jun 25, 2021 | [Nexobrid (concentrate of proteolytic enzymes enriched in bromelain)](https://newscience.ac/complete-response-letters/nexobrid-concentrate-of-proteolytic-enzymes-enriched-in-bromelain) | MediWound | how a trial was run; how the drug is made; a factory inspection; safety | approved Dec 28, 2022 |
| Jun 17, 2021 | [Miplyffa (arimoclomol)](https://newscience.ac/complete-response-letters/miplyffa-arimoclomol) | Orphazyme | not shown to work well enough | approved Sep 20, 2024 |
| Jun 14, 2021 | [norepinephrine bitartrate](https://newscience.ac/complete-response-letters/norepinephrine-bitartrate) | Nevakar | a factory inspection | approved Oct 6, 2022 |
| May 28, 2021 | [Zonisade (zonisamide)](https://newscience.ac/complete-response-letters/zonisade-zonisamide) | Azurity Pharmaceuticals | a factory inspection | approved Jul 15, 2022 |
| Apr 30, 2021 | [carmustine](https://newscience.ac/complete-response-letters/carmustine) | Accord Healthcare | how the drug is made | approved May 16, 2022 |
| Apr 29, 2021 | [daptomycin](https://newscience.ac/complete-response-letters/daptomycin-baxter-healthcare) | Baxter Healthcare | animal and laboratory studies | approved Jan 25, 2022 |
| Apr 27, 2021 | [Elfabrio (pegunigalsidase alfa)](https://newscience.ac/complete-response-letters/elfabrio-pegunigalsidase-alfa) | Chiesi | not shown to work well enough; a factory inspection | approved May 9, 2023 |
| Apr 23, 2021 | [Adbry (tralokinumab)](https://newscience.ac/complete-response-letters/adbry-tralokinumab) | LEO Pharma | the device that gives the drug | approved Dec 27, 2021 |
| Apr 22, 2021 | [Norliqva (amlodipine)](https://newscience.ac/complete-response-letters/norliqva-amlodipine) | CMP Development | a factory inspection | approved Feb 24, 2022 |
| Mar 12, 2021 | [Besremi (ropeginterferon alfa-2b)](https://newscience.ac/complete-response-letters/besremi-ropeginterferon-alfa-2b) | PharmaEssentia | the device that gives the drug; a factory inspection | approved Nov 12, 2021 |
| Feb 23, 2021 | [Tadliq (tadalafil)](https://newscience.ac/complete-response-letters/tadliq-tadalafil) | CMP Development | a factory inspection | approved Jun 17, 2022 |
| Feb 12, 2021 | [Sovuna (hydroxychloroquine sulfate)](https://newscience.ac/complete-response-letters/sovuna-hydroxychloroquine-sulfate) | Novitium Pharma | not shown to match an earlier drug or dose | approved Jan 14, 2022 |
| Jan 28, 2021 | [Konvomep (omeprazole and sodium bicarbonate)](https://newscience.ac/complete-response-letters/konvomep-omeprazole-and-sodium-bicarbonate) | Azurity Pharmaceuticals | how the drug is made; not shown to work well enough | approved Aug 30, 2022 |
| Jan 21, 2021 | [Dyanavel XR 10 (amphetamine)](https://newscience.ac/complete-response-letters/dyanavel-xr-10-amphetamine) | Emory Partners | a factory inspection; patents and legal rules | approved Nov 4, 2021 |
| Jan 8, 2021 | [cefazolin](https://newscience.ac/complete-response-letters/cefazolin) | HQ Specialty Pharma | animal and laboratory studies; how the drug is made | approved May 8, 2023 |

### 2020

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 22, 2020 | [acetaminophen](https://newscience.ac/complete-response-letters/acetaminophen-innopharma-licensing) | InnoPharma Licensing | animal and laboratory studies; how the drug is made; a factory inspection; patents and legal rules | approved Jun 3, 2022 |
| Dec 18, 2020 | [Leqvio (inclisiran)](https://newscience.ac/complete-response-letters/leqvio-inclisiran) | Novartis Pharmaceuticals | a factory inspection | approved Dec 22, 2021 |
| Dec 3, 2020 | [Furoscix (furosemide)](https://newscience.ac/complete-response-letters/furoscix-furosemide) | scPharmaceuticals | the device that gives the drug; safety; not shown to work well enough; how a trial was run; how the drug is made; a factory inspection | approved Oct 7, 2022 |
| Nov 23, 2020 | [Xofluza (baloxavir marboxil)](https://newscience.ac/complete-response-letters/xofluza-baloxavir-marboxil) | Genentech | safety | approved for another use or form |
| Nov 13, 2020 | [Zimhi (naloxone hcl)](https://newscience.ac/complete-response-letters/zimhi-naloxone-hcl) | Adamis Pharmaceuticals | how the drug is made; animal and laboratory studies; the device that gives the drug; not shown to match an earlier drug or dose; safety | approved Oct 15, 2021 |
| Nov 13, 2020 | [Lybalvi (olanzapine and samidorphan)](https://newscience.ac/complete-response-letters/lybalvi-olanzapine-and-samidorphan) | Alkermes | a factory inspection | approved May 28, 2021 |
| Nov 13, 2020 | [Enjaymo (sutimlimab)](https://newscience.ac/complete-response-letters/enjaymo-sutimlimab) | Bioverativ | a factory inspection | approved Feb 4, 2022 |
| Nov 12, 2020 | [fexinidazole](https://newscience.ac/complete-response-letters/fexinidazole) | Sanofi | the label or the name | approved Jul 16, 2021 |
| Nov 6, 2020 | [Qelbree (viloxazine hydrochloride)](https://newscience.ac/complete-response-letters/qelbree-viloxazine-hydrochloride) | Supernus Pharmaceuticals | a factory inspection | approved Apr 2, 2021 |
| Nov 6, 2020 | [Combogesic (acetaminophen and ibuprofen)](https://newscience.ac/complete-response-letters/combogesic-acetaminophen-and-ibuprofen) | AFT Pharmaceuticals | not shown to work well enough; how a trial was run; a factory inspection; how the drug is made; safety | approved Mar 1, 2023 |
| Oct 16, 2020 | [Atorvaliq (atorvastatin calcium)](https://newscience.ac/complete-response-letters/atorvaliq-atorvastatin-calcium) | CMP Development | not shown to match an earlier drug or dose; safety; a factory inspection | approved Feb 1, 2023 |
| Aug 13, 2020 | [Hyftor (sirolimus)](https://newscience.ac/complete-response-letters/hyftor-sirolimus) | Nobelpharma | how the drug is made; a factory inspection | approved Mar 22, 2022 |
| Aug 3, 2020 | [peanut (arachis hypogaea) allergen extract](https://newscience.ac/complete-response-letters/peanut-arachis-hypogaea-allergen-extract) | DBV Technologies | not shown to work well enough; safety; the device that gives the drug | not approved so far |
| Jul 23, 2020 | [Adlarity (donepezil)](https://newscience.ac/complete-response-letters/adlarity-donepezil) | Corium | safety; how the drug is made; not shown to match an earlier drug or dose; the device that gives the drug; a factory inspection | approved Mar 11, 2022 |
| Jun 26, 2020 | [Zynrelef Kit (bupivacaine and meloxicam)](https://newscience.ac/complete-response-letters/zynrelef-kit-bupivacaine-and-meloxicam) | Heron Therapeutics | how the drug is made; animal and laboratory studies; a factory inspection | approved May 12, 2021 |
| Jun 15, 2020 | [Seglentis (celecoxib and tramadol hydrochloride)](https://newscience.ac/complete-response-letters/seglentis-celecoxib-and-tramadol-hydrochloride) | Esteve Pharmaceuticals | a factory inspection | approved Oct 15, 2021 |
| May 26, 2020 | [Roszet (rosuvastatin and ezetimibe)](https://newscience.ac/complete-response-letters/roszet-rosuvastatin-and-ezetimibe) | Althera Life Sciences | how the drug is made; a factory inspection | approved Mar 23, 2021 |
| May 18, 2020 | [micafungin](https://newscience.ac/complete-response-letters/micafungin) | Par Sterile Products | how the drug is made; animal and laboratory studies; a factory inspection | approved Jun 16, 2021 |
| Apr 24, 2020 | [acetaminophen](https://newscience.ac/complete-response-letters/acetaminophen-b-braun-medical) | B. Braun Medical | a factory inspection; patents and legal rules | approved Feb 18, 2021 |
| Mar 24, 2020 | [Rizafilm (rizatriptan)](https://newscience.ac/complete-response-letters/rizafilm-rizatriptan) | IntelGenx | how the drug is made; a factory inspection; patents and legal rules | approved Apr 14, 2023 |
| Mar 20, 2020 | [vancomycin](https://newscience.ac/complete-response-letters/vancomycin) | Xellia Pharmaceuticals | animal and laboratory studies | approved Aug 26, 2021 |
| Mar 13, 2020 | [Sutab (sodium sulfate, magnesium sulfate, and potassium chloride)](https://newscience.ac/complete-response-letters/sutab-sodium-sulfate-magnesium-sulfate-and-potassium-chloride) | Braintree Laboratories | a factory inspection | approved Nov 10, 2020 |
| Feb 28, 2020 | [Kloxxado (naloxone hydrochloride)](https://newscience.ac/complete-response-letters/kloxxado-naloxone-hydrochloride) | Hikma Pharmaceuticals | how the drug is made; animal and laboratory studies; the device that gives the drug; a factory inspection | approved Apr 29, 2021 |
| Jan 28, 2020 | [Cystadrops (cysteamine)](https://newscience.ac/complete-response-letters/cystadrops-cysteamine) | Recordati Rare Diseases | a factory inspection; how the drug is made | approved Aug 19, 2020 |
| Jan 14, 2020 | [cyclophosphamide](https://newscience.ac/complete-response-letters/cyclophosphamide-ingenus-pharmaceuticals) | Ingenus Pharmaceuticals | a factory inspection | approved Jul 30, 2020 |
| Jan 10, 2020 | [Soaanz (torsemide)](https://newscience.ac/complete-response-letters/soaanz-torsemide) | Sarfez Pharmaceuticals | a factory inspection | approved Jun 14, 2021 |

### 2019

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 20, 2019 | [Sesquient (fosphenytoin sodium)](https://newscience.ac/complete-response-letters/sesquient-fosphenytoin-sodium) | Sedor Pharmaceuticals | safety; how the drug is made; not shown to match an earlier drug or dose; patents and legal rules | approved Nov 5, 2020 |
| Dec 19, 2019 | [Vocabria (cabotegravir)](https://newscience.ac/complete-response-letters/vocabria-cabotegravir) | ViiV Healthcare | how the drug is made | approved Jan 21, 2021 |
| Dec 19, 2019 | [Cabenuva Kit (cabotegravir and rilpivirine)](https://newscience.ac/complete-response-letters/cabenuva-kit-cabotegravir-and-rilpivirine) | ViiV Healthcare | a factory inspection; how the drug is made | approved Jan 21, 2021 |
| Dec 17, 2019 | [Entyvio (vedolizumab)](https://newscience.ac/complete-response-letters/entyvio-vedolizumab) | Takeda Pharmaceuticals | the device that gives the drug; how the drug is made; a factory inspection | approved Sep 27, 2023 |
| Nov 4, 2019 | [romidepsin](https://newscience.ac/complete-response-letters/romidepsin) | Teva Pharmaceuticals | how the drug is made; a factory inspection | approved Mar 13, 2020 |
| Oct 18, 2019 | [Xipere (triamcinolone acetonide)](https://newscience.ac/complete-response-letters/xipere-triamcinolone-acetonide) | Clearside Biomedical | a factory inspection; safety; how the drug is made; patents and legal rules | approved Oct 22, 2021 |
| Oct 1, 2019 | [cyclophosphamide](https://newscience.ac/complete-response-letters/cyclophosphamide-auromedics-pharma) | AuroMedics Pharma | animal and laboratory studies; how the drug is made; a factory inspection | approved Aug 25, 2021 |
| Sep 30, 2019 | [Breztri Aerosphere (budesonide, glycopyrrolate and formoterol fumarate)](https://newscience.ac/complete-response-letters/breztri-aerosphere-budesonide-glycopyrrolate-and-formoterol-fumarate) | AstraZeneca | not shown to work well enough | approved Jul 23, 2020 |
| Aug 28, 2019 | [Semglee (insulin glargine)](https://newscience.ac/complete-response-letters/semglee-insulin-glargine) | Mylan | not shown to match an earlier drug or dose; a factory inspection; how the drug is made; the device that gives the drug | approved Jun 11, 2020 |
| Aug 19, 2019 | [Vyondys 53 (golodirsen)](https://newscience.ac/complete-response-letters/vyondys-53-golodirsen) | Sarepta Therapeutics | safety; animal and laboratory studies; not shown to work well enough | approved Dec 12, 2019 |
| Aug 14, 2019 | [Wakix (pitolisant)](https://newscience.ac/complete-response-letters/wakix-pitolisant) | Bioprojet Pharma | not shown to work well enough; how a trial was run | approved for another use or form |
| Aug 7, 2019 | [Eysuvis (loteprednol etabonate)](https://newscience.ac/complete-response-letters/eysuvis-loteprednol-etabonate) | Kala Pharmaceuticals | not shown to work well enough | approved Oct 26, 2020 |
| Jul 19, 2019 | [fluorescein sodium and benoxinate hydrochloride](https://newscience.ac/complete-response-letters/fluorescein-sodium-and-benoxinate-hydrochloride) | Bausch Health Ireland | how the drug is made; a factory inspection | approved Mar 9, 2020 |
| Jun 20, 2019 | [Ryaltris (olopatadine hydrochloride and mometasone furoate)](https://newscience.ac/complete-response-letters/ryaltris-olopatadine-hydrochloride-and-mometasone-furoate) | Glenmark Pharmaceuticals | a factory inspection; how the drug is made | approved Jan 13, 2022 |
| Jun 19, 2019 | [Bronchitol (mannitol)](https://newscience.ac/complete-response-letters/bronchitol-mannitol) | Chiesi | not shown to work well enough; safety; a factory inspection; the device that gives the drug | approved Oct 30, 2020 |
| Jun 6, 2019 | [acetaminophen](https://newscience.ac/complete-response-letters/acetaminophen-mylan-laboratories) | Mylan Laboratories | animal and laboratory studies; how the drug is made; a factory inspection; patents and legal rules | approved Jan 15, 2021 |
| May 2, 2019 | [Barhemsys (amisulpride)](https://newscience.ac/complete-response-letters/barhemsys-amisulpride) | Acacia Pharma | a factory inspection | approved Feb 26, 2020 |
| Apr 1, 2019 | [Gimoti (metoclopramide)](https://newscience.ac/complete-response-letters/gimoti-metoclopramide) | Evoke Pharma | not shown to match an earlier drug or dose; the device that gives the drug | approved Jun 19, 2020 |
| Mar 29, 2019 | [Nayzilam (midazolam)](https://newscience.ac/complete-response-letters/nayzilam-midazolam) | Proximagen | a factory inspection; how the drug is made; the device that gives the drug | approved May 17, 2019 |
| Mar 22, 2019 | [Anjeso (meloxicam)](https://newscience.ac/complete-response-letters/anjeso-meloxicam) | Recro Pharma | not shown to work well enough; safety; how the drug is made | approved Feb 20, 2020 |
| Jan 29, 2019 | [Kynmobi (apomorphine)](https://newscience.ac/complete-response-letters/kynmobi-apomorphine) | Sunovion Pharmaceuticals | safety; the device that gives the drug; not shown to match an earlier drug or dose | approved May 21, 2020 |
| Jan 23, 2019 | [Genosyl (nitric oxide)](https://newscience.ac/complete-response-letters/genosyl-nitric-oxide) | Vero Biotech | how the drug is made; a factory inspection; patents and legal rules; the device that gives the drug; safety | approved Dec 20, 2019 |
| Jan 17, 2019 | [Trodelvy (sacituzumab govitecan)](https://newscience.ac/complete-response-letters/trodelvy-sacituzumab-govitecan) | Immunomedics | a factory inspection | approved Apr 22, 2020 |

### 2018

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 12, 2018 | [epinephrine](https://newscience.ac/complete-response-letters/epinephrine-international-medication-systems) | International Medication Systems | patents and legal rules | approved Aug 15, 2022 |
| Nov 30, 2018 | [Xaracoll (bupivacaine hydrochloride)](https://newscience.ac/complete-response-letters/xaracoll-bupivacaine-hydrochloride) | Innocoll Pharmaceuticals | animal and laboratory studies; how the drug is made | approved Aug 28, 2020 |
| Nov 20, 2018 | [tetracaine hydrochloride](https://newscience.ac/complete-response-letters/tetracaine-hydrochloride) | Valeant Pharmaceuticals Ireland | a factory inspection | approved Mar 12, 2019 |
| Nov 2, 2018 | [Olinvyk (oliceridine)](https://newscience.ac/complete-response-letters/olinvyk-oliceridine) | Trevena | safety; animal and laboratory studies; how the drug is made | approved Aug 7, 2020 |
| Sep 12, 2018 | [efavirenz, lamivudine and tenofovir disoproxil fumarate](https://newscience.ac/complete-response-letters/efavirenz-lamivudine-and-tenofovir-disoproxil-fumarate) | AB Pharmaceuticals | a factory inspection | approved Mar 15, 2019 |
| Aug 24, 2018 | [Welchol (colesevelam)](https://newscience.ac/complete-response-letters/welchol-colesevelam) | Daiichi Sankyo | a factory inspection | approved Apr 3, 2019 |
| Jul 20, 2018 | [Numbrino (cocaine hydrochloride)](https://newscience.ac/complete-response-letters/numbrino-cocaine-hydrochloride) | Lannett Holdings | safety; how the drug is made; not shown to match an earlier drug or dose | approved Jan 10, 2020 |
| Jun 26, 2018 | [pemetrexed](https://newscience.ac/complete-response-letters/pemetrexed-actavis) | Actavis | a factory inspection; how the drug is made | approved Aug 21, 2020 |
| Jun 25, 2018 | [Ozobax (baclofen)](https://newscience.ac/complete-response-letters/ozobax-baclofen) | Metacel Pharmaceuticals | how the drug is made | approved Sep 18, 2019 |
| Jun 15, 2018 | [Duobrii (halobetasol propionate and tazarotene)](https://newscience.ac/complete-response-letters/duobrii-halobetasol-propionate-and-tazarotene) | Dow Pharmaceutical Sciences | animal and laboratory studies; not shown to match an earlier drug or dose | approved Apr 25, 2019 |
| May 25, 2018 | [Kanjinti (trastuzumab)](https://newscience.ac/complete-response-letters/kanjinti-trastuzumab) | Amgen | a factory inspection | approved Jun 13, 2019 |
| May 15, 2018 | [Jeuveau (botulinum toxin type A)](https://newscience.ac/complete-response-letters/jeuveau-botulinum-toxin-type-a) | Evolus | how the drug is made | approved Feb 1, 2019 |
| Apr 20, 2018 | [Trazimera (trastuzumab)](https://newscience.ac/complete-response-letters/trazimera-trastuzumab) | Pfizer | how the drug is made | approved Mar 11, 2019 |
| Mar 30, 2018 | [Herzuma (trastuzumab)](https://newscience.ac/complete-response-letters/herzuma-trastuzumab) | Celltrion | a factory inspection; how the drug is made | approved Dec 14, 2018 |
| Mar 23, 2018 | [Eticovo (etanercept)](https://newscience.ac/complete-response-letters/eticovo-etanercept) | Samsung Bioepis | how the drug is made | approved Apr 25, 2019 |
| Mar 22, 2018 | [Jatenzo (testosterone undecanoate)](https://newscience.ac/complete-response-letters/jatenzo-testosterone-undecanoate) | Clarus Therapeutics | not shown to work well enough; safety; how a trial was run; animal and laboratory studies | approved Mar 27, 2019 |
| Mar 19, 2018 | [daptomycin](https://newscience.ac/complete-response-letters/daptomycin-hospira) | Hospira | a factory inspection; how the drug is made | approved Jun 21, 2021 |
| Feb 28, 2018 | [Truxima (rituximab)](https://newscience.ac/complete-response-letters/truxima-rituximab) | Celltrion | not shown to match an earlier drug or dose; a factory inspection; how the drug is made | approved Nov 28, 2018 |
| Feb 22, 2018 | [bortezomib](https://newscience.ac/complete-response-letters/bortezomib-hospira) | Hospira | a factory inspection; how the drug is made | approved May 2, 2022 |

### 2017

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 21, 2017 | [Twirla (levonorgestrel and ethinyl estradiol)](https://newscience.ac/complete-response-letters/twirla-levonorgestrel-and-ethinyl-estradiol) | Agile Therapeutics | not shown to work well enough; how a trial was run; how the drug is made; safety; a factory inspection | approved Feb 14, 2020 |
| Oct 26, 2017 | [Cligavyx (fulvestrant)](https://newscience.ac/complete-response-letters/cligavyx-fulvestrant) | Teva Pharmaceuticals | animal and laboratory studies; the device that gives the drug; how the drug is made | approved Aug 19, 2019 |
| Oct 20, 2017 | [Xyosted (autoinjector) (testosterone enanthate)](https://newscience.ac/complete-response-letters/xyosted-autoinjector-testosterone-enanthate) | Antares Pharma | safety | approved Sep 28, 2018 |
| Oct 11, 2017 | [Dsuvia (sufentanil)](https://newscience.ac/complete-response-letters/dsuvia-sufentanil) | AcelRx Pharmaceuticals | safety; the device that gives the drug | approved Nov 2, 2018 |
| Sep 1, 2017 | [Soluprep S (chlorhexidine gluconate and isopropyl alcohol)](https://newscience.ac/complete-response-letters/soluprep-s-chlorhexidine-gluconate-and-isopropyl-alcohol) | 3M Health Care | not shown to work well enough; how a trial was run; how the drug is made; animal and laboratory studies; safety | approved Aug 8, 2018 |
| Aug 28, 2017 | [Vesicare LS (solifenacin succinate)](https://newscience.ac/complete-response-letters/vesicare-ls-solifenacin-succinate) | Astellas Pharma | a factory inspection; how the drug is made | approved May 26, 2020 |
| Jul 28, 2017 | [Jornay PM (methylphenidate hydrochloride)](https://newscience.ac/complete-response-letters/jornay-pm-methylphenidate-hydrochloride) | Ironshore Pharmaceuticals & Development | safety | approved Aug 8, 2018 |
| Jul 13, 2017 | [Evenity (romosozumab)](https://newscience.ac/complete-response-letters/evenity-romosozumab) | Amgen | safety | approved Apr 9, 2019 |
| Jul 10, 2017 | [Dextenza (dexamethasone)](https://newscience.ac/complete-response-letters/dextenza-dexamethasone) | Ocular Therapeutix | a factory inspection | approved Nov 30, 2018 |
| Jun 9, 2017 | [Udenyca (pegfilgrastim)](https://newscience.ac/complete-response-letters/udenyca-pegfilgrastim) | Coherus BioSciences | not shown to match an earlier drug or dose; how a trial was run | approved Nov 2, 2018 |
| Jun 2, 2017 | [Remodulin (treprostinil)](https://newscience.ac/complete-response-letters/remodulin-treprostinil) | United Therapeutics | the device that gives the drug; how the drug is made | approved Jul 30, 2018 |
| May 23, 2017 | [Infugem (gemcitabine)](https://newscience.ac/complete-response-letters/infugem-gemcitabine) | Sun Pharmaceutical Industries | a factory inspection; the device that gives the drug | approved Jul 16, 2018 |
| May 5, 2017 | [Imvexxy (estradiol)](https://newscience.ac/complete-response-letters/imvexxy-estradiol) | TherapeuticsMD | safety | approved May 29, 2018 |
| Mar 24, 2017 | [Licart (diclofenac epolamine)](https://newscience.ac/complete-response-letters/licart-diclofenac-epolamine) | IBSA Institut Biochimique | how a trial was run; not shown to match an earlier drug or dose; safety; how the drug is made | approved Dec 19, 2018 |
| Mar 22, 2017 | [Elepsia XR (levetiracetam)](https://newscience.ac/complete-response-letters/elepsia-xr-levetiracetam) | Sun Pharma Advanced Research | not shown to match an earlier drug or dose; safety; a factory inspection | approved Dec 20, 2018 |
| Feb 17, 2017 | [Rextovy (naloxone)](https://newscience.ac/complete-response-letters/rextovy-naloxone) | Amphastar Pharmaceuticals | the device that gives the drug; safety; a factory inspection | approved Mar 7, 2023 |

### 2016

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 23, 2016 | [Primatene Mist (epinephrine)](https://newscience.ac/complete-response-letters/primatene-mist-epinephrine) | Armstrong Pharmaceuticals | the device that gives the drug; a factory inspection; animal and laboratory studies; how a trial was run | approved Nov 7, 2018 |
| Dec 19, 2016 | [Xelpros (latanoprost)](https://newscience.ac/complete-response-letters/xelpros-latanoprost) | Sun Pharma Advanced Research | a factory inspection; how the drug is made | approved Sep 12, 2018 |
| Nov 23, 2016 | [Milprosa (progesterone)](https://newscience.ac/complete-response-letters/milprosa-progesterone) | Ferring Pharmaceuticals | not shown to work well enough; how the drug is made; a factory inspection; not shown to match an earlier drug or dose; animal and laboratory studies | approved Apr 29, 2020 |
| Sep 30, 2016 | [Cassipa (buprenorphine and naloxone)](https://newscience.ac/complete-response-letters/cassipa-buprenorphine-and-naloxone) | Teva Pharmaceuticals | a factory inspection; safety | approved Sep 7, 2018 |
| Sep 15, 2016 | [Fluorodopa F18 (fluorodopa F 18)](https://newscience.ac/complete-response-letters/fluorodopa-f18-fluorodopa-f-18) | The Feinstein Institute for Medical Research | not shown to work well enough; how a trial was run; how the drug is made | approved Oct 10, 2019 |
| Aug 30, 2016 | [Xeglyze (abametapir)](https://newscience.ac/complete-response-letters/xeglyze-abametapir) | Dr. Reddy’s Laboratories | a factory inspection | approved Jul 24, 2020 |
| Jun 24, 2016 | [Ziextenzo (pegfilgrastim)](https://newscience.ac/complete-response-letters/ziextenzo-pegfilgrastim) | Sandoz | not shown to match an earlier drug or dose; how the drug is made | approved Nov 4, 2019 |
| Jun 24, 2016 | [Avaclyr (acyclovir)](https://newscience.ac/complete-response-letters/avaclyr-acyclovir) | Fera Pharmaceuticals | not shown to match an earlier drug or dose; how the drug is made; how a trial was run | approved Mar 29, 2019 |
| Jun 22, 2016 | [Ezallor Sprinkle (rosuvastatin)](https://newscience.ac/complete-response-letters/ezallor-sprinkle-rosuvastatin) | Salamandra | a factory inspection | approved Dec 18, 2018 |
| May 27, 2016 | [Austedo (deutetrabenazine)](https://newscience.ac/complete-response-letters/austedo-deutetrabenazine) | Teva Pharmaceuticals | safety; animal and laboratory studies; how the drug is made | approved Apr 3, 2017 |
| May 10, 2016 | [Ztlido (lidocaine)](https://newscience.ac/complete-response-letters/ztlido-lidocaine) | Scilex Pharmaceuticals | not shown to match an earlier drug or dose; how a trial was run; animal and laboratory studies; safety; patents and legal rules | approved Feb 28, 2018 |
| May 4, 2016 | [bortezomib](https://newscience.ac/complete-response-letters/bortezomib-dr-reddy-s-laboratories) | Dr. Reddy’s Laboratories | how the drug is made; not shown to match an earlier drug or dose; a factory inspection | approved Oct 4, 2019 |
| Apr 28, 2016 | [Phexx (lactic acid, citric acid, potassium bitartrate)](https://newscience.ac/complete-response-letters/phexx-lactic-acid-citric-acid-potassium-bitartrate) | Evofem | not shown to work well enough; how a trial was run; the device that gives the drug; a factory inspection | approved May 22, 2020 |
| Apr 15, 2016 | [Mycapssa (octreotide)](https://newscience.ac/complete-response-letters/mycapssa-octreotide) | Camargo Pharmaceutical Services | not shown to work well enough; not shown to match an earlier drug or dose; how a trial was run; a factory inspection | approved Jun 26, 2020 |

### 2015

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Dec 9, 2015 | [Ablysinol (dehydrated alcohol)](https://newscience.ac/complete-response-letters/ablysinol-dehydrated-alcohol) | Belcher Pharmaceuticals | safety; how the drug is made; a factory inspection | approved Jun 21, 2018 |
| Aug 27, 2015 | [Repatha (evolocumab)](https://newscience.ac/complete-response-letters/repatha-evolocumab) | Amgen | not shown to work well enough | approved for another use or form |
| May 29, 2015 | [leuprolide acetate](https://newscience.ac/complete-response-letters/leuprolide-acetate) | ELC Group | not shown to work well enough; how a trial was run; how the drug is made; not shown to match an earlier drug or dose | approved Aug 28, 2018 |
| Jan 30, 2015 | [Nocdurna (desmopressin)](https://newscience.ac/complete-response-letters/nocdurna-desmopressin) | Ferring Pharmaceuticals | not shown to work well enough; safety; not shown to match an earlier drug or dose; animal and laboratory studies | approved Jun 21, 2018 |

### 2014

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Feb 12, 2014 | [Posimir (bupivacaine)](https://newscience.ac/complete-response-letters/posimir-bupivacaine) | Durect | safety | approved Feb 1, 2021 |

### 2013

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Nov 4, 2013 | [Radiogenix System (sodium pertechnetate tc99m)](https://newscience.ac/complete-response-letters/radiogenix-system-sodium-pertechnetate-tc99m) | NorthStar Medical Radioisotopes | how the drug is made; the device that gives the drug; a factory inspection | approved Feb 8, 2018 |
| Sep 12, 2013 | [Hepzato (melphalan)](https://newscience.ac/complete-response-letters/hepzato-melphalan) | Delcath Systems | safety; not shown to match an earlier drug or dose; the device that gives the drug; how the drug is made; a factory inspection | approved Aug 14, 2023 |
| Jun 28, 2013 | [Belsomra (suvorexant)](https://newscience.ac/complete-response-letters/belsomra-suvorexant) | Merck | safety; how the drug is made | approved Aug 13, 2014 |
| Jun 6, 2013 | [Fotivda (tivozanib hydrochloride)](https://newscience.ac/complete-response-letters/fotivda-tivozanib-hydrochloride) | AVEO Pharmaceuticals | safety; how a trial was run; how the drug is made | approved Mar 10, 2021 |
| May 3, 2013 | [cyclophosphamide](https://newscience.ac/complete-response-letters/cyclophosphamide-roxane-laboratories) | Roxane Laboratories | how the drug is made | approved Sep 16, 2013 |

### 2012

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Jul 26, 2012 | [Abilify Maintena Kit (aripiprazole)](https://newscience.ac/complete-response-letters/abilify-maintena-kit-aripiprazole) | Otsuka Pharmaceutical | a factory inspection | approved Feb 28, 2013 |
| Mar 28, 2012 | [Northera (droxidopa)](https://newscience.ac/complete-response-letters/northera-droxidopa) | Chelsea Therapeutics | not shown to work well enough; how a trial was run; not shown to match an earlier drug or dose; how the drug is made | approved Feb 18, 2014 |
| Jan 17, 2012 | [Farxiga (dapagliflozin)](https://newscience.ac/complete-response-letters/farxiga-dapagliflozin) | Bristol-Myers Squibb | safety; not shown to work well enough | approved Jan 8, 2014 |

### 2011

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Feb 28, 2011 | [Mavenclad (cladribine)](https://newscience.ac/complete-response-letters/mavenclad-cladribine) | EMD Serono | safety; not shown to match an earlier drug or dose; how the drug is made | approved Mar 29, 2019 |

### 2010

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| Feb 10, 2010 | [Ofirmev (acetaminophen)](https://newscience.ac/complete-response-letters/ofirmev-acetaminophen) | Cadence Pharmaceuticals | a factory inspection | approved Nov 2, 2010 |

### 2009

| Last letter | Drug | Company | What stood in the way | Since then |
|---|---|---|---|---|
| May 15, 2009 | [Alsuma (autoinjector) (sumatriptan)](https://newscience.ac/complete-response-letters/alsuma-autoinjector-sumatriptan) | King Pharmaceuticals | the device that gives the drug | approved Jun 29, 2010 |
<!-- letters:end -->

## How it was made, and its limits

- An AI read each letter in full, named the drug and chose the one sentence that states each reason. That choice is a judgment and can be wrong. Nobody at the FDA or at the companies checked it.
- A script then checked that every sentence stands in its letter. `[blacked out]` marks words the FDA hid. An empty sentence means the FDA blacked out that whole part.
- The FDA has published only a part of its letters, most of them about drugs it approved in the end. The shares describe these letters, not every refusal.
- The letters' text comes from scans, so a figure can be misread. The letter itself, linked in every row, is what counts.
- Approval dates come from Drugs@FDA and, for vaccines, blood, cell and gene products, from the FDA's website.
- Not investment or medical advice.

A mistake? Open an issue with the letter's file name.

## Use it

The FDA's letters are in the public domain. The dataset is free to use under [CC BY 4.0](LICENSE): name NewScience and link to https://newscience.ac/complete-response-letters.
## Companion Open Datasets and Live Alerts (NewScience)

- **Announced Clinical Trial Readouts (306 results, 169 drugs):** [newscience.ac/outcomes](https://newscience.ac/outcomes?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/clinical-trial-readouts) | [Zenodo DOI 10.5281/zenodo.25668741](https://doi.org/10.5281/zenodo.25668741)
- **AI-Designed Drugs Primary-Source Attribution (38 of 141 AI-designed):** [newscience.ac/ai-designed-drugs](https://newscience.ac/ai-designed-drugs?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/ai-designed-drugs-clinical-evidence)
- **FDA PDUFA Decision Calendar (when the FDA decides on each drug, with the company's own sentence):** [newscience.ac/pdufa-calendar](https://newscience.ac/pdufa-calendar?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/pdufa-calendar)
- **FDA Complete Response Letters (339 applications, 454 letters):** [newscience.ac/complete-response-letters](https://newscience.ac/complete-response-letters?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/fda-complete-response-letters)
- **After the Paper (what happened after landmark drug and AI-bio papers):** [newscience.ac/after-the-paper](https://newscience.ac/after-the-paper?utm_source=github&utm_medium=repo)
- **Free weekly email alerts (up to 5 drugs or FDA dates):** click **Follow by email** on any page. For same-day alerts, full 8-dataset CSV/JSON downloads, sourced dossiers on all 731 drugs, and API keys/webhooks, see [Researcher Pro ($49/mo) and Institutional Feed ($299/mo)](https://newscience.ac/pricing?utm_source=github&utm_medium=repo).
- **MCP Server (11 read-only tools, no API key required):** `https://newscience.ac/api/mcp`
- [Clinical trial results expected in 2027](https://github.com/founden-bot/expected-trial-results-2027), by quarter, each with the company's own sentence
- [Who presents when at the J.P. Morgan Healthcare Conference 2027](https://github.com/founden-bot/jpm-healthcare-conference-2027), with a calendar file
- [Biotech catalyst calendar 2027](https://newscience.ac/biotech-catalyst-calendar): FDA dates and expected results together, by company

## Apache Parquet Direct Load & Q1 2027 Biotech Catalyst Bundle

Load the Apache Parquet snapshot directly in Python (`pandas` / `pyarrow` / `duckdb`):

```python
import pandas as pd
df = pd.read_parquet("https://raw.githubusercontent.com/founden-bot/fda-complete-response-letters/main/data/fda_complete_response_letters.parquet")
print(len(df), df.columns.tolist())
```

- **Look up one drug, company, ticker or trial:** `https://newscience.ac/verify/<name>`, for example [SRPT](https://newscience.ac/verify/SRPT?utm_source=github&utm_medium=readme&utm_campaign=lookup) or [imlifidase](https://newscience.ac/verify/imlifidase?utm_source=github&utm_medium=readme&utm_campaign=lookup). As JSON: `https://newscience.ac/api/v1/verify-trial?q=SRPT`. No key.
- **How often does a refused drug come back?** [Of 48 drugs refused only over their factory in 2024 and 2025, 30 have been approved since](https://newscience.ac/blog/fda-refused-over-factory-what-happens-next?utm_source=github&utm_medium=readme&utm_campaign=factory-refusals), against 8 of 21 where the FDA doubted that the drug works.
- [Six clinical datasets, CSV and Parquet](https://doi.org/10.5281/zenodo.25679262) (version 1.1.1, with corrected FDA dates)
- [JPM meeting planner for Excel and the browser](https://github.com/founden-bot/jpm-healthcare-conference-2027#plan-coverage-by-company) to divide talks among colleagues and prepare questions from upcoming filings and trial results
- **J.P. Morgan Healthcare Conference 2027 Schedule (98 presenting companies, Jan 11 to 14, 2027):** https://newscience.ac/jpm-healthcare-conference-2027?utm_source=github&utm_medium=readme&utm_campaign=fda-complete-response-letters
- **Biotech Catalyst Calendar 2027 (conference talks, expected trial results and FDA dates by company):** https://newscience.ac/biotech-catalyst-calendar?utm_source=github&utm_medium=readme&utm_campaign=fda-complete-response-letters
- **Weekly Primary-Source Biotech Briefing (Substack):** https://newscienceac.substack.com
- **Same-day change alerts, all 731 drug dossiers & API keys:** https://newscience.ac/pricing?utm_source=github&utm_medium=readme&utm_campaign=fda-complete-response-letters
