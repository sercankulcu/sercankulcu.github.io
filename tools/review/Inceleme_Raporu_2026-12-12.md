> **Durum (2026-12-13):** Doğrulanmış 102 bulgu TR/EN notlarda ve ilgili sunumlarda düzeltildi (commit df23847). Bulgu başlığında **[suspected]** yazan 28 bulgu açık: kaynağı açılamadığı için dokunulmadı; düzeltmeden önce birincil kaynakla doğrulanmalı.

# Teknik inceleme raporu — 6 ders (2026-12-12)

Yalnız Türkçe ders notları incelendi (İngilizceler çeviri). Kodlar JDK 21 / zig cc ile derlenip çalıştırıldı, çözümlü örnekler Python ile yeniden hesaplandı. Hiçbir dosya değiştirilmedi.

| Ders | Rapor | Bulgu | Doğrulanmış | Şüpheli | Orta |
|---|---|---|---|---|---|
| Algoritmik Oyun Kuramı | AGT1 | 4 | 3 | 1 | 1 |
| Algoritmik Oyun Kuramı | AGT2 | 10 | 5 | 5 | 1 |
| Veri Yapıları | DS1 | 15 | 14 | 1 | 3 |
| Veri Yapıları | DS2 | 3 | 3 | 0 | 1 |
| Java ile Nesne Yönelimli Programlama | JAVA1 | 13 | 11 | 2 | 3 |
| Java ile Nesne Yönelimli Programlama | JAVA2 | 31 | 25 | 6 | 6 |
| Bilgisayar ve Programlamaya Giriş | COMP1 | 16 | 12 | 4 | 2 |
| Bilgisayar ve Programlamaya Giriş | COMP2 | 9 | 9 | 0 | 3 |
| Algoritmalar | ALG | 13 | 11 | 2 | 0 |
| İşletim Sistemleri | OS1 | 4 | 1 | 3 | 0 |
| İşletim Sistemleri | OS2 | 12 | 8 | 4 | 1 |
| **Toplam** | | **130** | 102 | 28 | 21 |

# Algoritmik Oyun Kuramı

## AGT1

Scope: Bolum_00 … Bolum_07 `*_Ders_Notu.html`. I extracted the text with a parser and read all eight notes end to end, including the worked examples, code traces, "Kendini Dene" answers and reference lists. I also checked the slider widgets in `../slides/deck/kaydirici.js` (cournot, denetim, kirpma).

I recomputed the numbers with Python. Every recomputation matched the text:
- **Ch 0:** all exercises.
- **Ch 1:** Bayes chains; the medical, rain and level-3 signal examples; the poker updates; the product-launch tree with EVPI/EVSI; Hurwicz thresholds.
- **Ch 2:**
  - XOX: 549,946 minimax nodes; alpha-beta node counts of 20,866 / 7,865 / 18,297 / 7,275.
  - Nim tree sizes of 12 / 28 / 86 / 447 / 1,038,768.
  - Connect Four: depth-1…7 minimax and alpha-beta node counts, and root values +3/0/+6/0/+6/0/+8; the 69 windows; E(s) examples.
  - Knuth–Moore table; 2/3-game numbers.
- **Ch 3:** all mixed equilibria (inspection, hide-and-seek, BoS, chicken, stag hunt, channel, language game 3/4 and 1/5); the brute-force TFT minimum of 9 over 1,024 plans; Bertrand on a 1-TL grid; `ele()`, `maksimin()` and the penalty game.
- **Ch 4:**
  - VCG project and quiz; Myerson payments.
  - Gale–Shapley runs: uniqueness of stable matchings; X's manipulation, checked by enumerating all lies; the Boston example.
  - TTC examples.
- **Ch 5:** revenue formulas and the reserve table, including the grid `gelir(r)`; risk-averse bids; winner's curse; double auction; McAfee.
- **Ch 6:**
  - Adoption dynamics; pricing optimum and scenarios; the in-game Table 6.7 (all three levels, (3,3) = 167.0, continuous optimum (−2.11, 9.51)).
  - GSP/VCG; equilibrium deviations; quality-score GSP; Bayesian averages and fake-review thresholds; budgets.
- **Ch 7:** all rule outcomes on the 13-voter profile; Kemeny scores (44, runners-up 43); IRV monotonicity; Borda IIA; D'Hondt and Hare.

The notes are numerically very clean. The findings below are the only problems I could substantiate.

---

### AGT1-1. "Kâr payı" is defined as the no-network-effect price, but the formula uses a different quantity (40 vs 10)   [verified] [medium]
- **Location:** Bolum_06_Cevrim_Ici_Platformlar_Ders_Notu.html, in three places:
  - › 6.3.1 İki taraflı fiyatlandırma ilkeleri › "Kâr payı (markup), ağ etkisi olmasaydı platformun bir katılımcıdan alacağı fiyat ile maliyet arasındaki farktır" (HTML line 495)
  - › 6.3.5 Genel kural › "Ağ etkisi olmasaydı … en iyi fiyat a/2'dir … Kuraldaki nA terimi bu tekel fiyatıdır" (HTML line 595)
  - › 6.3.4 › "Alıcının kâr payı ise 40'tır" (HTML line 571)
- **Category:** misleading / inconsistency
- **Problem:** By the note's own definition, A's markup is the price the platform would charge A without network effects. With eA = eB = 0 the demand is nA = 20 − pA, so that price is a/2 = 10 (and nA = 10). But the rule pA = nA − eB·nB uses nA = 40, the participation at the network-effect optimum, and the text calls 40 "alıcının kâr payı". These are not the same number. The term nA is the monopoly (Lerner) markup formula p − c = n / |∂n/∂p|, evaluated at the actual equilibrium participation (here |∂n/∂p| = 1). It is not the price that would be charged without network effects. The sentence "Kuraldaki nA terimi bu tekel fiyatıdır" therefore teaches something false: students who apply the stated definition get 10 − 45 = −35, not −5. The §6.3.7 extension (pA = nA/sA − eB·nB/sB) is consistent with the Lerner reading, not with the stated definition.
- **Evidence:**
  - Without network effects: maximise pA(20 − pA), which gives pA = 10 and nA = 10.
  - With network effects (Örnek 6.5): nA = 40, nB = 60, pA = 40 − 0.75·60 = −5.
  - So the "markup" in the formula is 40, not 10.
- **Reference:** M. Armstrong, "Competition in two-sided markets", RAND J. Econ. 37(3), 2006, §3: price = cost − external benefit + (participation / demand slope); reference (not fetched).
- **Correction:**
  - Replace the 6.3.1 sentence with: "Kâr payı (markup), tek taraflı bir tekelin kullandığı p − c = n / |∂n/∂p| kâr payı formülünün katılımın gerçekleşen düzeyinde değerlendirilmiş hâlidir; bu modelde talep eğimi 1 olduğundan A tarafının kâr payı nA'dır."
  - In 6.3.5, replace "Kuraldaki nA terimi bu tekel fiyatıdır" with: "Doğrusal talepte tekel kâr payı katılımcı sayısına eşittir (p = n); kuraldaki nA terimi bu formülün ağ etkili dengedeki katılımla (40) değerlendirilmiş hâlidir. Ağ etkisi olmasaydı katılım ve fiyat a/2 = 10 olurdu."

### AGT1-2. Chess finiteness attributed to draw rules that are claims, not automatic terminations   [verified] [low]
- **Location:** Bolum_02_Oyunlar_ve_Temsiller_Ders_Notu.html, in two places:
  - › 2.2.8 Satranç bir genişletilmiş form oyunudur › "Beraberlik pat, üç kez aynı konumun tekrarı ya da 50 hamle kuralıyla oluşabilir" (HTML line 709)
  - › 2.3.3 › "sonlu (beraberlik kuralları oyunun sonsuza dek sürmesini engeller)" (HTML line 804)
- **Category:** misleading
- **Problem:** Threefold repetition and the 50-move rule only let a player claim a draw; the game continues if nobody claims. Finiteness, which Zermelo's theorem needs, is guaranteed only by the automatic rules (fivefold repetition and the 75-move rule, FIDE since 2014), or by assuming the repetition or 50-move rule ends the game.
- **Evidence:** FIDE Laws of Chess, Art. 9.2 and 9.3 (draw on a claim) and Art. 9.6 (automatic draw on fivefold repetition or 75 moves).
- **Reference:** FIDE Handbook, Laws of Chess (effective 2014 onward), Art. 9; reference (not fetched).
- **Correction:**
  - 2.2.8: "… pat, üç kez tekrar ya da 50 hamle kuralına dayanan beraberlik talebiyle ya da kendiliğinden (beş kez tekrar, 75 hamle kuralı) oluşabilir."
  - 2.3.3: "sonlu (beş kez tekrar ve 75 hamle kuralı oyunun sonsuza dek sürmesini engeller)".

### AGT1-3. vNM expected-utility theorem dated 1944; the axiomatic proof appeared in the 1947 second edition   [verified] [low]
- **Location:** Bolum_01_Karar_Kurami_Ders_Notu.html, in two places:
  - › 1.1.4 Beklenen fayda › "kuramı 1944'te sistemli biçimde kuran John von Neumann ile Oskar Morgenstern … (von Neumann ve Morgenstern, 1944)" (HTML line 235)
  - › 1.1.6 › "von Neumann ve Morgenstern … bulunduğunu … gösterdi" (HTML line 283)
- **Category:** reference
- **Problem:** The 1944 first edition of *Theory of Games and Economic Behavior* states the utility axioms (§3.6) but defers the proof. The derivation of expected utility from the axioms (Teorem 1.1) was published in the Appendix "The axiomatic treatment of utility" of the 2nd edition (1947). Citing only 1944 for the theorem is historically imprecise.
- **Evidence:** TGEB 2nd ed. (1947), Appendix; the preface to the 2nd ed. notes the added proof.
- **Reference:** J. von Neumann, O. Morgenstern, *Theory of Games and Economic Behavior*, 2nd ed., Princeton University Press, 1947, Appendix; reference (not fetched).
- **Correction:** At the end of the 1.1.6 paragraph, add "(aksiyomlar 1944'te, ispat 1947 tarihli 2. baskının ekinde)". Add the 2nd-edition entry to Kaynaklar.

### AGT1-4. Zermelo (1913) credited with the modern determinacy theorem   [suspected] [low]
- **Location:** Bolum_02_Oyunlar_ve_Temsiller_Ders_Notu.html, in two places:
  - › 2.1.3 Kısa tarihçe › Tablo 2.1, row 1913: "Zermelo: … bir taraf kazanmayı ya da iki taraf beraberliği garanti eder" (HTML line 286)
  - › 2.2.8 › "Ernst Zermelo 1913'te bu tür oyunlar için temel bir sonuç ispatladı" plus Teorem 2.1 (HTML line 716)
- **Category:** reference
- **Problem:** Historians of game theory point out that Zermelo's 1913 paper proved something narrower: if a winning position exists, the win can be forced within a bounded number of moves. It did not use backward induction. The "win/lose/draw is determined" statement in Teorem 2.1 was completed later by König (1927) and Kalmár (1928/29); Kuhn (1953) generalised it. Calling Teorem 2.1 "Zermelo" is common textbook usage, so this is a nuance, not an outright error.
- **Evidence:** U. Schwalbe, P. Walker, "Zermelo and the early history of game theory", *Games and Economic Behavior* 34(1), 123–137, 2001.
- **Reference:** Schwalbe & Walker (2001); reference (not fetched).
- **Correction:** In Tablo 2.1, write: "Zermelo: satrançta kazanan konumların analizi; sonlu mükemmel bilgili oyunların belirliliği sonradan König (1927) ve Kalmár (1928) ile tamamlanır." Alternatively, keep the name and add after Teorem 2.1: "(teoremin bugünkü biçimi König ve Kalmár'ın katkılarıyla tamamlanmıştır)".

---

Total: 4 (verified 3, suspected 1)

## AGT2

Scope: `files/agt/notlar/Bolum_08` … `Bolum_14` (`*_Ders_Notu.html`). None of the notes has a simulation. Their inline scripts are only the host guard and the print helper.

Verification scripts are in `scratchpad/agt2/` (`c8.py`, `nf.py`, `c9.py`, `ch10/`–`ch14/`). Everything below was recomputed in Python and matches the text, so none of it is reported:
- **Ch. 8:**
  - Tables 8.2–8.5 and Examples 8.3–8.7, including the bisection traces. The traces stop after 6 and 7 rounds and return 1992.19 and 4992.19.
  - The BPR and M/M/1 numbers.
  - Braess: 65 → 80, the 6,000-vehicle split (1,500/3,000), and the optimum of 258,750 (64.7).
  - The atomic Braess best-response dynamic: Φ 26 → 23 → 21 → 20, exactly four pure NE (26/29/29/32, all with Φ = 20), and 24 without the shortcut. The 3-driver exercise has a unique NE (all on the zigzag, total 18) and minimum total 16.
  - Pairwise stability over all 64 graphs: exactly 4 stars and 3 cycles.
  - The unilateral network-formation brute force over 4,096 profiles: α = 0.5 gives only the complete graph (15); α = 1.5 gives the star (22.5) and the cycle (22); α = 2.5 gives the star (25.5) and the path (27.5).
  - The tolls and the proportional/max-min fairness numbers.
- **Ch. 9:**
  - Pigou: 4/3, and Tables 9.4/9.5. For x^p the values are p = 10 → 3.51 and p = 100 → 18.33.
  - The (5/3, 1/3) smoothness grid.
  - The Braess PoA of 1.237.
  - Load balancing:
    - {2,2,1,1}: NE makespans {3, 4}.
    - {3,3,3,1,1,1}: NE makespans {4, 6}.
    - The Level 2 game: NE totals {12.5, 13}.
    - {5,4,3,2}: NE makespans {7, 8, 9}.
    - {3,2,2,1}: NE makespans {4, 5}.
    - {3,3,2,2,2}: NE makespans {6, 7}.
  - The fair-cost-sharing equilibria: 2/6, 3/8 and 1/2.
  - The H_n chain and Table 9.13.
  - All "Kendini Dene" answers.
- **Ch. 10–14:** every worked example, table and "Kendini Dene" answer, recomputed by sub-reviewers using the same method.

Ch. 8 and 9 have no findings. Their reference metadata was also checked (Rosenthal 1973, Monderer–Shapley 1996, Roughgarden–Tardos 2002, Finn–Horowitz 1979, Anshelevich et al. 2004, Milchtaich 2006, Roughgarden 2006, and others).

---

### AGT2-1. Aziz–Mackenzie called the first *finite* envy-free protocol; Brams–Taylor (1995) already was   [verified] [medium]
- **Location:** Bolum_11_Algoritmik_Adalet_ve_Etik_Ders_Notu.html › 11.4.5 Orantılı ama kıskançlı: üç kişilik örnek › "n kişi için kıskançsız bir paylaşım bulan ve sonlu sayıda soruyla biten ilk algoritmadır" (HTML line 995)
- **Category:** reference
- **Problem:** Brams and Taylor (1995) already gave a discrete envy-free protocol for any n that always ends after finitely many queries. Its number of queries has no bound that depends only on n. What Aziz and Mackenzie (2016) did first was a **bounded** protocol. The note's own reference title says so: "A discrete and bounded envy-free cake cutting protocol…" (line 1643).
- **Evidence:** Brams–Taylor is the standard "finite but unbounded" n-person envy-free protocol. Procaccia's Handbook of COMSOC, ch. 13 (§13.4), sets it against the open question of bounded protocols, which Aziz–Mackenzie answered.
- **Reference:** S. J. Brams, A. D. Taylor, "An envy-free cake division protocol", American Mathematical Monthly 102(1), 9–18, 1995; H. Aziz, S. Mackenzie, FOCS 2016 (not fetched).
- **Correction:** "n kişi için kıskançsız bir paylaşım bulan ve soru sayısı yalnız n'ye bağlı bir sınırla sınırlı ilk algoritmadır (Brams–Taylor 1995 yöntemi de sonlu adımda biter, ama soru sayısı sınırsızdır)."

### AGT2-2. At r = n no contribution level is weakly dominant, and incentives are not "aligned"   [verified] [low]
- **Location:** Bolum_10_Coklu_Ajan_Sistemleri_Ders_Notu.html › 10.5.4 İkilem ne zaman vardır? › "Tam katkı zayıf baskındır: hiçbir zaman daha kötü değildir." (HTML line 1508); also 10.5.6 › "r ≥ n ise tam katkı (zayıf) baskındır. Her iki durumda da bireysel ve sosyal teşvik aynı yöndedir." (HTML line 1537)
- **Category:** misleading
- **Problem:** At r = n the payoff is u_i = e + (r/n)K − (1 − r/n)k_i = e + K, so k_i has no effect at all. Every contribution gives exactly the same payoff against every profile. Weak dominance needs a strict improvement against at least one profile, so no strategy is weakly dominant here. The player is simply indifferent. The line just before even says "Oyuncu katkı verse de vermese de kazancı değişmez."
- **Evidence:** The coefficient of k_i is −(1 − r/n) = 0. With n = 4, e = 10, r = 4, every k_1 gives u_1 = 10 + K.
- **Reference:** Shoham & Leyton-Brown, Multiagent Systems (2009), Def. 3.3.5 (weak dominance).
- **Correction:**
  - Line 1508: "Oyuncu bütün katkı düzeyleri arasında kayıtsızdır; hiçbir strateji ötekinden kesin iyi değildir."
  - Line 1537: "r = n ise oyuncu kayıtsızdır, r > n ise tam katkı kesin baskındır. Bu durumlarda bireysel teşvik sosyal teşvike ters düşmez."

### AGT2-3. Summary narrows the exception in Theorem 11.2 to "perfect prediction only"   [verified] [low]
- **Location:** Bolum_11_Algoritmik_Adalet_ve_Etik_Ders_Notu.html › 11.6 Özet › "Taban oranları farklıysa tahmin eşitliği ile eşitlenmiş olasılıklar, mükemmel tahmin dışında, birlikte sağlanamaz." (HTML line 1490)
- **Category:** inconsistency
- **Problem:** Theorem 11.2 (line 583) and its proof (line 587) correctly give a wider exception: FPR = 0 with PPV = 1, or no positive predictions at all. Perfect prediction is only a special case. A classifier with no false positives and equal TPR < 1 in both groups satisfies both criteria without being perfect, so the summary is false as stated.
- **Evidence:** Two groups with base rates 0.5 and 0.32, FP = 0 and TPR = 0.5 in both. This gives PPV = 1, TPR = 0.5 and FPR = 0 in both groups, so both criteria hold.
- **Reference:** A. Chouldechova, Big Data 5(2), 2017; the note's own Theorem 11.2.
- **Correction:** "…tahmin eşitliği ile eşitlenmiş olasılıklar, hiç yanlış pozitif olmaması (FPR = 0, PPV = 1; mükemmel tahmin bunun özel hâlidir) ya da kimseye olumlu karar verilmemesi gibi uç durumlar dışında birlikte sağlanamaz."

### AGT2-4. "A better model satisfies all criteria with perfect prediction" contradicts the note's own remark on demographic parity   [verified] [low]
- **Location:** Bolum_11_Algoritmik_Adalet_ve_Etik_Ders_Notu.html › 11.3.7 Sık yapılan hata › "Taban oranları farklıyken bu ancak mükemmel tahminle olur." (HTML line 776)
- **Category:** inconsistency
- **Problem:** "Bütün ölçütler" includes demographic parity. Line 678 correctly says perfect prediction does **not** satisfy it, because selection rates then equal the different base rates (0.50 and 0.32).
- **Evidence:** Under perfect prediction the selection rate equals the base rate: 0.50 against 0.32, a ratio of 0.64.
- **Reference:** The note's line 678; Kleinberg, Mullainathan, Raghavan, ITCS 2017.
- **Correction:** "“Daha iyi model bütün ölçütleri sağlar.” Taban oranları farklıyken tahmin eşitliği ile eşitlenmiş olasılıklar ancak uç durumlarda (ör. mükemmel tahmin) birlikte sağlanır; demografik eşitlik ise mükemmel tahminde bile sağlanmaz."

### AGT2-5. "Maximal extractable value" attributed to Daian et al. (2020)   [verified] [low]
- **Location:** Bolum_14_Gelecek_Yonelimler_Ders_Notu.html › 14.4.6 MEV ve sandviç saldırısı › Tanım 14.12 "MEV (maksimum elde edilebilir değer, maximal extractable value) … (Daian vd., 2020)" (HTML line 1071)
- **Category:** reference
- **Problem:** Daian et al. coined the term as *miner* extractable value, as the paper title in the note's own reference list shows (line 1539). The "maximal" expansion came later from the Flashbots/Ethereum community (around 2021–22), especially after the move to proof-of-stake.
- **Evidence:** Definition (line 1071) and reference title (line 1539) disagree.
- **Reference:** P. Daian et al., "Flash Boys 2.0: Frontrunning in Decentralized Exchanges, Miner Extractable Value, and Consensus Instability", IEEE S&P 2020; ethereum.org "Maximal extractable value (MEV)" page (not fetched).
- **Correction:** "MEV (maksimum elde edilebilir değer, *maximal extractable value*; ilk adıyla *miner extractable value*, Daian vd., 2020): …"

### AGT2-6. The 2×2 fictitious-play convergence result stated without its tie-breaking condition   [suspected] [low]
- **Location:** Bolum_13_Ogrenme_ve_Adaptasyon_Ders_Notu.html › 13.2.5 Uzun vade: frekanslar dengeye yakınsar › "2×2 oyunlar … (Miyasawa, 1961)." (HTML line 459); summary at HTML line 1463
- **Category:** misleading
- **Problem:** Miyasawa's result relies on a particular tie-breaking rule. Monderer and Sela (1996) built a degenerate 2×2 game in which fictitious play does not converge under another tie-breaking rule. "Every 2×2 game" is therefore too strong. The claim does hold for nondegenerate (generic) 2×2 games.
- **Evidence:** Literature, not fetched.
- **Reference:** D. Monderer, A. Sela, "A 2×2 game without the fictitious play property", Games and Economic Behavior 14, 144–148, 1996; Fudenberg & Levine, The Theory of Learning in Games (1998), ch. 2.
- **Correction:**
  - Line 459: "2×2 oyunlar (Miyasawa, 1961; eşitliklerin belirli bir kuralla bozulması koşuluyla; genel konumdaki 2×2 oyunlarda bu koşul gerekmez)."
  - Line 1463: "genel konumdaki 2×2 (Miyasawa)".

### AGT2-7. Fictitious-play convergence in potential games cited to the wrong Monderer–Shapley paper   [suspected] [low]
- **Location:** Bolum_13_Ogrenme_ve_Adaptasyon_Ders_Notu.html › 13.2.5 › "Potansiyel oyunlar (Monderer ve Shapley, 1996)." (HTML line 460); reference list, HTML line 1606
- **Category:** reference
- **Problem:** The GEB paper "Potential games" covers potential functions and the finite improvement property. The result that fictitious play converges in (weighted) potential games is in the authors' other 1996 paper (JET), which is missing from the reference list.
- **Evidence:** The GEB paper refers to the JET paper for this property (from memory, not fetched).
- **Reference:** D. Monderer, L. S. Shapley, "Fictitious play property for games with identical interests", Journal of Economic Theory 68(1), 258–265, 1996.
- **Correction:** Add this entry to Kaynaklar and cite it at line 460: "(Monderer ve Shapley, 1996b)".

### AGT2-8. Bitcoin's first-price fee auction presented as a thing of the past   [suspected] [low]
- **Location:** Bolum_14_Gelecek_Yonelimler_Ders_Notu.html › 14.4.2 İşlem ücreti açık artırmaları › "İlk blokzincirlerin kullandığı tasarımda her işlem bir ücret teklif eder" (HTML line 912)
- **Category:** outdated
- **Problem:** The wording suggests pay-your-bid fee auctions are history. Bitcoin still uses one today. Only Ethereum switched to base fee plus tip (EIP-1559, London upgrade, August 2021).
- **Evidence:** Bitcoin has no protocol-level base fee. Miners order transactions by fee rate, and each transaction pays its own bid.
- **Reference:** EIP-1559 (eips.ethereum.org/EIPS/eip-1559); T. Roughgarden, "Transaction Fee Mechanism Design", EC 2021, §1 (not fetched).
- **Correction:** "Bitcoin'in bugün de kullandığı (Ethereum'un da 2021'e kadar kullandığı) tasarımda her işlem bir ücret teklif eder."

### AGT2-9. "Experimental behaviour resembles intermediate λ" overstates the QRE fit   [suspected] [low]
- **Location:** Bolum_12_Davranissal_ve_Kolektif_Karar_Ders_Notu.html › 12.1.11 Asimetrik Yazı-Tura › "Deneylerdeki davranış orta λ değerlerine benzer." (HTML line 516)
- **Category:** misleading
- **Problem:** With the note's payoffs (Table 12.6), the logit QRE never gives P(Top) above about 0.85, for any λ. Where P(Left) is about 0.16–0.18, P(Top) is only about 0.72–0.77. Goeree and Holt (2001) observed about 96% Top and 16% Left (from memory). The model gets the direction of the own-payoff effect right but not its size.
- **Evidence:**
  - A λ sweep with a bisection solver for the logit equations (HTML line 496) gives a maximum P(Top) of 0.847 at λ ≈ 0.03.
  - Other points: λ = 0.05 → (0.818, 0.219); λ = 0.07 → (0.772, 0.179); λ = 0.1 → (0.713, 0.154).
- **Reference:** J. K. Goeree, C. A. Holt, "Ten little treasures of game theory and ten intuitive contradictions", AER 91(5), 2001 (not fetched).
- **Correction:** "Deneylerdeki davranışın yönü orta λ değerleriyle uyumludur; ancak gözlenen Üst oranı (yaklaşık %96) bu basit logit modelin ulaşabildiği en yüksek değerin (yaklaşık 0,85) üstündedir."

### AGT2-10. Robertson–Webb query model described as "proposed by Robertson and Webb"   [suspected] [low]
- **Location:** Bolum_11_Algoritmik_Adalet_ve_Etik_Ders_Notu.html › 11.4.1 Pasta kesme modeli › "Robertson ve Webb'in önerdiği standart modelde iki tür soru vardır" (HTML line 798)
- **Category:** reference
- **Problem:** The model is named after Robertson and Webb (1998), who use these operations implicitly. Woeginger and Sgall (2007) formalised it as a query model.
- **Evidence:** Procaccia, Handbook of COMSOC, ch. 13 §13.2 (not fetched).
- **Reference:** J. Robertson, W. Webb, Cake-Cutting Algorithms, A K Peters, 1998; G. J. Woeginger, J. Sgall, "On the complexity of cake cutting", Discrete Optimization 4(2), 2007.
- **Correction:** "Robertson ve Webb'in (1998) adıyla anılan ve Woeginger ile Sgall'ın (2007) biçimlendirdiği standart modelde iki tür soru vardır."

Total: 10 (verified 5, suspected 5)

# Veri Yapıları

## DS1

Scope: Bolum_01 … Bolum_07 *_Ders_Notu.html. All Java code compiled and run with JDK 21; worked examples, traces and complexity claims recomputed. None of the seven notes contains a simulation script (only site guard / print helpers).

### DS1-1. "Sorting the smaller part first" does not by itself bound quicksort's stack to O(log n)   [verified] [medium]
- **Location:** Bolum_03_Diziler_Ders_Notu.html › 3.5.7 Sıralama algoritmalarının maliyeti › footnote under Table 3.25: "Önce küçük parçayı sıralayan gerçeklemeler en kötü durumda da O(log n)'de kalır." (HTML line 2150)
- **Category:** complexity
- **Problem:** If both parts are sorted with recursive calls, the order of the calls does not matter. When the larger part is called, the current frame is still on the stack. Java has no tail-call elimination, so on a worst-case input the depth is still Θ(n). The O(log n) bound needs this scheme: recurse on the smaller part, then handle the larger part in a loop (manual tail-call elimination). Each recursive call then gets at most half the elements.
- **Evidence:** On a sorted input with first-element pivot, the smaller part is empty at each level. The larger recursive call (n−1 elements) is made while the caller's frame is still active, so the frames nest n deep. With the loop version, the only recursive call is on a part of size ≤ n/2, so the depth is ≤ log2 n.
- **Reference:** Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed., Problem 7-4 "Stack depth for quicksort" (reference, not fetched). Sedgewick & Wayne, *Algorithms* 4th ed., §2.3.
- **Correction:** "Küçük parçayı özyinelemeyle, büyük parçayı döngüyle (kuyruk çağrısını elle kaldırarak) sıralayan gerçeklemeler en kötü durumda da O(log n) ek bellekte kalır."

### DS1-2. Collection hierarchy predates Java 21 (SequencedCollection missing); API docs cited as Java SE 17   [verified] [medium]
- **Location:** Bolum_06 › 6.1.1 "Java Koleksiyon Çerçevesi: liste tarafı", Şekil 6.1 + "Iterable en tepededir; Collection onu genişletir; List, Set ve Queue da Collection'ı genişletir" (HTML line 194); 6.6.1 "LinkedList, List'in yanında Deque (çift uçlu kuyruk) arayüzünü de uygular. Bu yüzden addFirst, addLast, removeFirst, removeLast … metotları da vardır" (HTML line 1647); 6.8 Özet "Hiyerarşi Iterable → Collection → List diye iner" (HTML line 2182); 6.11/6.12 "Oracle, Java SE 17 API belgeleri" (HTML lines 2310, 2318)
- **Category:** outdated
- **Problem:** Since Java 21 (JEP 431, Sequenced Collections), `List` is declared as `interface List<E> extends SequencedCollection<E>`, and `Deque` also extends `SequencedCollection`. `addFirst/addLast/removeFirst/removeLast/getFirst/getLast/reversed` are now `List` methods (so `ArrayList` has them too, `addFirst` being O(n) there). The note's hierarchy (figure, text, summary) omits this level, and line 1647 attributes `addFirst/removeFirst…` to LinkedList being a Deque, which is no longer what distinguishes it from ArrayList. The course runs on JDK 21, yet the references cite the Java SE 17 API.
- **Evidence:** JDK 21: `List.class.getInterfaces()[0]` prints `interface java.util.SequencedCollection` (ran in scratchpad/ds1/j06/T.java).
- **Reference:** JEP 431 "Sequenced Collections" (https://openjdk.org/jeps/431); Java SE 21 API, java.util.List (https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html) (not fetched).
- **Correction:** Add SequencedCollection between Collection and List/Deque in Şekil 6.1 and the summary ("Iterable → Collection → SequencedCollection → List (Java 21+)"); rewrite line 1647 as "LinkedList ayrıca Deque arayüzünü uygular; push, pop, offer, poll gibi kuyruk/yığın metotları buradan gelir. (Java 21'den beri addFirst, addLast, getFirst, removeFirst… List arayüzünde de vardır; ArrayList'te addFirst O(n)'dir.)"; cite "Oracle, Java SE 21 API Specification".

### DS1-3. Infix-to-prefix rule "pop only on strictly greater precedence" gives wrong prefix for the right-associative ^   [verified] [medium]
- **Location:** Bolum_07_Yiginlar_Ders_Notu.html › 7.5.9 Ara ekten öneke › "ama eşitte çıkarma yapılmaz, yalnız önceliği daha büyük (>) olanlar çıkarılır" (HTML line 1548); repeated in 7.5.9 "3. adımdaki “eşitte çıkarma yok” kuralı birleşme yönünü korumak içindir" (line 1567) and in 7.7 Özet "eşitte çıkarmadan soneke çevir" (line 1699)
- **Category:** misleading
- **Problem:** The note introduces ^ as a right-associative operator (Table 7.18, line 1305; and line 1357 gives the special rule for ^ in infix→postfix). The infix→prefix procedure is then stated as a general rule ("never pop on equal precedence") with no exception. Reversal swaps associativity in both directions, so for a right-associative operator the reversed pass must pop on equal precedence (≥), the opposite of the left-associative case. Applying the stated rule to A ^ B ^ C gives a wrong result.
- **Evidence:** A ^ B ^ C = A ^ (B ^ C). Reverse: C^B^A. With the stated ">" rule: C → out; ^ → push; B → out; ^ → top ^ is not > ^, so push; A → out; end → pop ^, ^. p = "CBA^^", reversed = "^^ABC" = (A ^ B) ^ C, which is wrong. The correct prefix is "^A^BC", and you get it only if equal-precedence ^ is popped. (The Java code excludes ^, so the code is not affected. The general rule in the text is.)
- **Reference:** Standard reverse-and-convert prefix method; operator associativity as in the note's own Table 7.18.
- **Correction:** At line 1548 add: "(Bu kural soldan birleşen işleçler içindir; sağdan birleşen ^ için ters çevrilmiş ifadede eşit öncelikte de çıkarma yapılır, yani ≥ kullanılır.)" Add the same qualifier to the 7.7 summary bullet.

### DS1-4. API reference pinned to Java SE 17   [verified] [low]
- **Location:** Bolum_01_Giris_Ders_Notu.html › 1.15 Kaynaklar › "Oracle, Java SE 17 API Specification" (HTML line 1364)
- **Category:** outdated
- **Problem:** The note cites the Java SE 17 API documentation. Java SE 21 (LTS, Sept 2023) and Java SE 25 (LTS, Sept 2025) have since been released, and the course's own toolchain is JDK 21. The cited classes (Integer, String, ArrayList, HashMap, HashSet) behave the same, so nothing in the note is wrong; only the version is stale.
- **Evidence:** All code in the note compiles and runs under JDK 21.0.3 with the stated outputs (see below), so the note's content matches Java 21.
- **Reference:** https://docs.oracle.com/en/java/javase/21/docs/api/ (reference (not fetched)); JDK release roadmap, https://www.oracle.com/java/technologies/java-se-support-roadmap.html (reference (not fetched)).
- **Correction:** "Oracle, Java SE 21 API Specification: java.lang.Integer, …" (or 25, whichever matches the course JDK).


### DS1-5. ArrayList is described as doubling its capacity; it actually grows by about 1.5x   [verified] [low]
- **Location:** Bolum_02_Algoritma_Analizi_Ders_Notu.html › 2.2.6 Amortize analiz › "Java'daki ArrayList öğelerini bir dizide tutar. … Dizi dolunca ise iki kat büyük yeni bir dizi ayrılır" (HTML line 601)
- **Category:** technical error / misleading
- **Problem:** The paragraph uses `java.util.ArrayList` as the example of a "doubling" growable array. OpenJDK's `ArrayList.grow` uses `newLength(oldCapacity, minGrowth, oldCapacity >> 1)`, so the new capacity is about 1.5 × the old one, not 2 ×. The amortized O(1) conclusion still holds for any constant growth factor above 1. The specific claim about ArrayList is wrong, though. Example 2.4 (capacity 1, 2, 4, 8, 16) is correct as a generic doubling array.
- **Evidence:** JDK 21.0.3. I filled an `ArrayList` and read its `elementData.length` through reflection (`--add-opens java.base/java.util=ALL-UNNAMED`). Capacities seen: `10 15 22 33 49 73 109 163 244`, i.e. ×1.5 each step.
- **Reference:** OpenJDK 21 source, `java/util/ArrayList.java`, method `grow(int minCapacity)` (reference (not fetched)). Also Goodrich, Tamassia, Goldwasser, *Data Structures and Algorithms in Java*, 6th ed., §7.2.2 and §7.2.3, which analyse doubling as a generic dynamic array rather than as ArrayList's actual policy.
- **Correction:** "Standart örnek, dolunca büyüyen dizidir (Java'daki ArrayList de böyle çalışır). Sona ekleme çoğu zaman tek adımdır: boş hücreye yazılır. Dizi dolunca ise daha büyük yeni bir dizi ayrılır ve bütün öğeler oraya kopyalanır; aşağıdaki örnekte kapasite iki katına çıkarılır (ArrayList'te yaklaşık 1,5 katına çıkar, sonuç değişmez)."

### DS1-6. System.arraycopy is said to create a new array   [verified] [low]
- **Location:** Bolum_03_Diziler_Ders_Notu.html › 3.2.6 Dizi kopyalama: referans mı, kopya mı? › "Üçü de yeni bir dizi oluşturur ve öğeleri tek tek kopyalar" (HTML line 569; list items at lines 571–573)
- **Category:** inconsistency
- **Problem:** The sentence says all three methods (Arrays.copyOf, clone, System.arraycopy) create a new array. System.arraycopy creates no array. It copies into a destination array that already exists, and it returns void. The third bullet in the same list says exactly this ("Var olan bir hedef diziye ... kopyalar"), so the text contradicts itself. Its cost is O(adet), not necessarily O(n) of the source.
- **Evidence:** API signature: `public static native void arraycopy(Object src, int srcPos, Object dest, int destPos, int length)`. The caller must allocate `dest` beforehand.
- **Reference:** Java SE 21 API, java.lang.System.arraycopy — https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/System.html#arraycopy(java.lang.Object,int,java.lang.Object,int,int) (reference, not fetched).
- **Correction:** "Gerçek bir kopya elde etmenin üç yaygın yolu vardır. İlk ikisi yeni bir dizi oluşturur; üçüncüsü öğeleri önceden oluşturulmuş bir hedef diziye kopyalar. Üçü de kopyaladığı öğe sayısıyla doğru orantılı, O(n) sürer:"

### DS1-7. C described as having no stack arrays with a run-time size (VLAs ignored)   [verified] [low]
- **Location:** Bolum_03_Diziler_Ders_Notu.html › 3.2.11 "Statik" ve "dinamik" diziler: C ve Java › Table 3.9 row "Stack bellekte dizi: int a[10]; — boyut derleme zamanında sabit" / row "Boyut: heap bellekte çalışma zamanında belirlenir" and text "Boyut ancak çalışma sırasında belli oluyorsa dizi heap bellekte malloc (C) ya da new (C++) ile ayrılır" (HTML lines 754–756, 762)
- **Category:** misleading
- **Problem:** The note says a C array whose size is known only at run time must go on the heap. That is not true for C. Since C99, a variable-length array (`int a[n];`) has automatic storage (in practice the stack), and its size is set at run time. VLAs are a conditional feature in C11/C17 but are supported by GCC and Clang. Also, `int a[10];` inside a function is an *automatic* array. In C terminology, "static" refers to `static` storage duration, which is not on the stack. The note puts "statik" in quotes, which softens this point.
- **Evidence:** `void f(int n){ int a[n]; a[n-1]=1; }` compiles with `cc -std=c17` (GCC/Clang). ISO/IEC 9899:1999 §6.7.5.2 (VLA); C11 §6.10.8.3 `__STDC_NO_VLA__`.
- **Reference:** ISO/IEC 9899:2018 (C17) §6.7.6.2 Array declarators; §6.2.4 Storage durations of objects (reference, not fetched).
- **Correction:** Add after the sentence on line 762: "(C99'dan beri boyutu çalışma zamanında belirlenen değişken uzunluklu diziler, int a[n];, stack bellekte de oluşturulabilir; ama büyük ya da ömrü fonksiyondan uzun diziler için malloc kullanılır.)" In Table 3.9, change the stack cell to "int a[10]; (C99 VLA: int a[n];) — fonksiyon bitince yok olur".

### DS1-8. s.remove(a[i]) is said to delete the wrong element; in the note's own example it throws   [verified] [low]
- **Location:** Bolum_04_Ozyineleme_Ders_Notu.html › 4.5.5 Alt kümeleri listeleme › "s.remove(a[i]) yazmak tehlikelidir: a[i] bir int olduğundan Java bunu indis olarak yorumlar ve yanlış öğeyi siler." (HTML line 1198)
- **Category:** misleading
- **Problem:** `List.remove(int)` does treat the value as an index, but for a = {1, 2, 3} it never gets as far as deleting a wrong element. The first undo happens in the call with i = 2 and s = [1, 2, 3]. There `s.remove(3)` is index 3 on a list of size 3, so it throws `IndexOutOfBoundsException`. Deleting a wrong element is only one possible outcome; throwing is the other, and it is what happens here.
- **Evidence:** Traced with the List contract: `remove(int index)` throws IndexOutOfBoundsException when index >= size(). At i = 2, size() = 3 and index = 3.
- **Reference:** Java SE 21 API, `java.util.List.remove(int)`: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html#remove(int) (reference, not fetched)
- **Correction:** "…Java bunu indis olarak yorumlar; ya yanlış öğe silinir ya da (örneğin {1, 2, 3} için ilk geri almada s.remove(3)) IndexOutOfBoundsException fırlatılır. Değere göre silmek gerekirse s.remove(Integer.valueOf(a[i])) yazılır."

### DS1-9. Wrong reason given for calling perm "multiple recursion" (contradicts Tanım 4.4)   [verified] [low]
- **Location:** Bolum_04_Ozyineleme_Ders_Notu.html › 4.5.7 Permütasyonları listeleme › "Çağrı sayısı sabit değil, değişkendir; bu tür özyinelemeye çoklu özyineleme denir." (HTML line 1270)
- **Category:** inconsistency
- **Problem:** Tanım 4.4 (line 802) defines multiple recursion as a call that can make more than two recursive calls. Line 1270 instead says the name comes from the number of calls being variable rather than fixed. These are different criteria. A method that always makes exactly three calls (for example t(n) in Kendini Dene, line 1854) is multiple recursion by the definition but would not be under the line 1270 reason. Under that reason, a method making 0, 1 or 2 calls would also count.
- **Evidence:** Compared line 802 with line 1270. Goodrich et al. define multiple recursion as a method that may make more than two recursive calls.
- **Reference:** Goodrich, Tamassia, Goldwasser, *Data Structures and Algorithms in Java*, 6th ed., §5.5 "Further Examples of Recursion" (multiple recursion).
- **Correction:** "Kökteki çağrı üç özyinelemeli çağrı yapar, yani bir çağrı ikiden çok çağrı yapabilir; bu yüzden metot çoklu özyinelemedir (Tanım 4.4). Çağrı sayısı düzeyden düzeye azalır: 3, 2, 1."

### DS1-10. Quicksort described as needing indexed random access   [verified] [low]
- **Location:** Bolum_05 › 5.3.9 Listeyi sıralama › "Hızlı sıralama ve heap sort gibi indisle rastgele erişim isteyen yöntemler ise bağlı listeye pek uymaz." (HTML line 1183)
- **Category:** misleading
- **Problem:** Quicksort's partition step scans forward only. Lomuto-style partitioning, or splitting nodes into "less / equal / greater" sublists, works on a singly linked list in O(n) per level, which gives O(n log n) expected time. Quicksort does not need random access. The real reasons merge sort is preferred for linked lists are its worst-case O(n log n), its stability, and the fact that splicing makes the merge cheap. Heap sort does need indexed access, so that half of the sentence is correct.
- **Evidence:** Partitioning only reads `p = p.sonraki` sequentially and relinks nodes. Sedgewick & Wayne note that quicksort can be adapted to linked lists, and merge sort is preferred because it is stable and needs no extra space.
- **Reference:** Sedgewick & Wayne, Algorithms 4e, §2.2 (linked-list merge sort exercise 2.2.17) and §2.3; Knuth TAOCP Vol. 3, §5.2.4 (reference not fetched).
- **Correction:** "Heap sort gibi indisle rastgele erişim isteyen yöntemler bağlı listeye uymaz. Hızlı sıralama bağlı listeye uyarlanabilir, ama en kötü durumu O(n²)'dir ve kararlı değildir; bu yüzden bağlı listede genellikle birleştirme sıralaması tercih edilir."

### DS1-11. Claims a singly linked list can only be printed backwards with O(n) extra memory   [verified] [low]
- **Location:** Bolum_05 › 5.4.6 Geri yönde yazdırma › "Bunun iki yolu vardır: özyineleme ya da değerleri bir yığına atıp geri okumak. İkisi de O(n) ek bellek harcar … Çift yönlü liste aynı işi O(1) ek bellekle yapar." (HTML line 1485)
- **Category:** misleading
- **Problem:** Recursion and an explicit stack are not the only two ways. There are two O(1)-extra-memory options:
  - Reverse the list in place with the note's own `listeyiTersCevir`, print it, then reverse it back. This costs O(n) time and O(1) extra memory.
  - Walk from the head to position k for k = n−1 … 0. This costs O(n²) time and O(1) extra memory.

  The real advantage of the doubly linked list is that it prints backwards in O(n) time and O(1) memory without modifying the list.
- **Evidence:** `listeyiTersCevir` (5.3.4) is stated in the note to run in O(n) time with O(1) extra memory. Calling it twice around the forward print yields reverse output with O(1) extra memory.
- **Reference:** Goodrich, Tamassia & Goldwasser, DSA in Java 6e, Ch. 3 (reference not fetched).
- **Correction:** "Tek yönlü listede geri yazdırma özyinelemeyle ya da yığınla O(n) ek bellekle yapılabilir. O(1) ek bellekle yapmak için liste ters çevrilip yazdırılır ve yeniden ters çevrilir; ama bu, yazdırma sırasında listeyi değiştirir. Çift yönlü liste aynı işi listeye dokunmadan, O(n) zaman ve O(1) ek bellekle yapar."

### DS1-12. Says the sentinel-to-sentinel link is "never broken again"   [verified] [low]
- **Location:** Bolum_05 › 5.4.7 Bekçi düğümler › "Liste kurulurken iki bekçi oluşturulup birbirine bağlanır ve bu bağlantı bir daha hiç bozulmaz." (HTML line 1501)
- **Category:** misleading
- **Problem:** The direct link `basBekci.sonraki == sonBekci` is overwritten by the first insertion: in Örnek 5.6, `başlık.sonraki = 10`. The link is restored only when the list becomes empty again. What actually stays fixed is that the two sentinel nodes themselves are never removed or replaced. Students may otherwise think the header and trailer always point at each other.
- **Evidence:** In the note's own Example 5.6, `arayaEkle(10, basBekci, sonBekci)` executes `once.sonraki = yeni` and `sonra.onceki = yeni`, so both links between the sentinels are replaced.
- **Reference:** the note's own Örnek 5.6 and Şekil 5.35.
- **Correction:** "Liste kurulurken iki bekçi oluşturulup birbirine bağlanır; bekçiler bir daha hiç silinmez ya da değiştirilmez, yalnız aralarına düğüm girip çıkar."

### DS1-13. Claim that `import java.util.*;` makes the compiler confuse or pick the wrong Stack is inaccurate   [verified] [low]
- **Location:** Bolum_07_Yiginlar_Ders_Notu.html › 7.1.4 Java arayüzü › Sık yapılan hata › "dosyada import java.util.*; ya da import java.util.Stack; varsa derleyici hangi Stack'in kastedildiğini karıştırabilir ya da beklenmedik sınıfı seçer" (HTML line 275)
- **Category:** misleading
- **Problem:** The two imports behave differently. A type-import-on-demand (`java.util.*`) is shadowed by a type of the same package, so the user's own `Stack` is chosen silently and correctly. There is no ambiguity and no unexpected class. Only a single-type import (`import java.util.Stack;`) shadows the package's own `Stack`. In that case the code then refers to `java.util.Stack`, which typically causes a compile error (e.g. `DiziYigin<E> implements Stack<E>` or an assignment no longer type-checks).
- **Evidence:** In the same directory as Stack.java and DiziYigin.java, `import java.util.*; ... Stack<Integer> s = new DiziYigin<>(4);` compiled and printed 1. Changing the import to `import java.util.Stack;` gave "error: incompatible types: cannot infer type arguments for DiziYigin<>".
- **Reference:** JLS SE 21 §6.4.1 (Shadowing) and §7.5.1/§7.5.2 (single-type vs on-demand imports).
- **Correction:** "Dosyada import java.util.Stack; varsa bu tekil içe aktarma kendi Stack arayüzümüzü gölgeler: kod java.util.Stack sınıfını kullanır ve genellikle derlenmez. (import java.util.*; ise aynı paketteki kendi Stack'imizi gölgelemez.) Kendi arayüzümüz kullanılıyorsa java.util.Stack içe aktarılmaz."

### DS1-14. Integer `==` pitfall stated only for values above 127   [verified] [low]
- **Location:** Bolum_07_Yiginlar_Ders_Notu.html › 7.3.11 En küçüğü O(1)'de veren yığın › "İki taraf da Integer olsaydı == nesne kimliğini karşılaştırırdı ve 127'den büyük değerlerde yanlış sonuç verebilirdi" (HTML line 1093)
- **Category:** misleading
- **Problem:** The guaranteed Integer cache (`Integer.valueOf`/autoboxing) covers −128…127. Identity comparison can therefore also fail for values below −128, not only for values above 127. A min-stack often holds negative values.
- **Evidence:** JLS §5.1.7 requires boxing to give identical references only for int values in −128..127. Outside that range, `==` on two boxed equal values may be false.
- **Reference:** JLS SE 21 §5.1.7 (Boxing Conversion); Integer.valueOf(int) Javadoc.
- **Correction:** "... ve −128…127 aralığının dışındaki değerlerde yanlış sonuç verebilirdi."

### DS1-15. "Banker's method" attributed to Goodrich & Tamassia   [suspected] [low]
- **Location:** Bolum_06 › 6.5.4 "Amortize analiz: neden katlayarak büyütülür?" › "Goodrich ve Tamassia bunu “bankacı yöntemi” diye anlatır" (HTML line 1468)
- **Category:** reference
- **Problem:** In Goodrich–Tamassia–Goldwasser (Data Structures and Algorithms in Java, 6th ed., §7.2.2) the argument is presented as an accounting/"cyber-dollar" scheme (computer as a coin-operated appliance), not under the name "banker's method"; "banker's method" is the terminology of Tarjan (1985) / Okasaki. The jeton argument itself (2 saved per cheap push under doubling) is correct.
- **Evidence:** Recollection of the textbook wording; not checked against the book text.
- **Reference:** Goodrich, Tamassia, Goldwasser, Data Structures and Algorithms in Java, 6th ed., Wiley 2014, §7.2.2 (not fetched); R. E. Tarjan, "Amortized computational complexity", SIAM J. Algebraic Discrete Methods 6(2), 1985.
- **Correction:** "Goodrich, Tamassia ve Goldwasser bunu bir muhasebe (jeton/“siber-dolar”) yöntemiyle anlatır; literatürde bankacı yöntemi (banker's method) olarak da bilinir."

Total: 15 (verified 14, suspected 1)

## DS2

Scope: `Bolum_08_Kuyruklar_ve_Deque` through `Bolum_14_Cizgeler` (`*_Ders_Notu.html`) in `files/data_structures/notlar/`.

What was checked: every code listing with non-trivial logic was compiled and run with JDK 21. That covers the circular queue and its growth, pencereMax, josephus, the iterative postorder, tree reconstruction, AVL insertion, heap construction and heap sort, String/Objects/List hash codes, CRC32, DJB2, the HashMap index mixing, HashSet iteration order, Dijkstra, lazy Prim and the Union-Find traces. Hand-checked items: every trace table and every "Kendini Dene" answer, the probe tables, the Knuth probe-count table, the AVL N(h) table, the red-black insert sequences, splay results, B-tree splits, Kruskal and Prim on the 10-vertex graph, the airport MST, and every bibliographic reference. Only the problems found are listed below. Chapters 8, 9, 11, 12 and 13 had no problems.

### DS2-1. `LocalDate` does not satisfy the bound `E extends Comparable<E>`   [verified] [medium]
- **Location:** Bolum_10_Arama_Agaclari_Ders_Notu.html › 10.2.2 Düğüm yapısı › "Integer, String ve LocalDate gibi sınıflar Comparable'ı gerçekler; bu yüzden hepsi anahtar olabilir." (HTML line 379)
- **Category:** code
- **Problem:** The node class is declared `class IkiliAgacDugum<E extends Comparable<E>>`. `java.time.LocalDate` implements `ChronoLocalDate`, which extends `Comparable<ChronoLocalDate>`, not `Comparable<LocalDate>`. So `LocalDate` falls outside the bound, and `IkiliAgacDugum<LocalDate>` does not compile. The sentence tells students that it can be used as a key with this class.
- **Evidence:** `javac` (JDK 21) on `IkiliAgacDugum<LocalDate> d = new IkiliAgacDugum<>(LocalDate.now());` gives `error: type argument LocalDate is not within bounds of type-variable E ... E extends Comparable<E>`. The same file compiles with `Integer` and `String`.
- **Reference:** Java SE 21 API, `java.time.LocalDate` ("implements Temporal, TemporalAdjuster, ChronoLocalDate, Serializable") and `java.time.chrono.ChronoLocalDate` ("extends ... Comparable<ChronoLocalDate>"), https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/LocalDate.html
- **Correction:** Either drop `LocalDate` from the example ("Integer ve String gibi sınıflar Comparable<E>'yi gerçekler…"), or widen the bound to `E extends Comparable<? super E>`, which accepts `LocalDate`, and say so in the sentence.

### DS2-2. Theorem 10.2 is false for n = 1 (strict inequality)   [verified] [low]
- **Location:** Bolum_10_Arama_Agaclari_Ders_Notu.html › 10.4.4 AVL yüksekliği neden O(log n)? › Teorem 10.2 "h < 2 log2 n" and the proof "n ≥ N(h) > 2^(h/2)" (around HTML lines 1448–1456)
- **Category:** math
- **Problem:** For h = 0, N(0) = 1 = 2^0, so N(h) > 2^(h/2) does not hold. For a one-node AVL tree, h = 0 and 2 log2 1 = 0, so "h < 2 log2 n" is false. The inequality N(h) > 2·N(h − 2) gives strict growth only from h ≥ 2.
- **Evidence:** Substituting n = 1, h = 0: 0 < 0 is false. N(0) = 1, so 1 > 2^0 = 1 is false.
- **Reference:** Standard AVL height bound, e.g. Goodrich–Tamassia–Goldwasser, *Data Structures and Algorithms in Java*, 6th ed., §11.3 (Proposition 11.2, stated as h < 2 log n + 2), and Knuth, TAOCP Vol. 3, §6.2.3.
- **Correction:** State it as "n ≥ N(h) ≥ 2^(h/2), dolayısıyla h ≤ 2 log2 n". Alternatively, keep the strict form but restrict it to n ≥ 2. The 1.44 log2(n + 2) sentence can stay as it is.

### DS2-3. "∞ + x = ∞ kendiliğinden doğru davranır" conflicts with the recommended `Integer.MAX_VALUE` sentinel   [verified] [low]
- **Location:** Bolum_14_Cizgeler_Ders_Notu.html › 14.2.3 Komşuluk matrisi: üç örnek › "∞ … toplamalarda kendiliğinden doğru davranır: ∞ artı herhangi bir sayı yine ∞'dur" (HTML line 942), followed by the box "Kenarsız hücreler açıkça Integer.MAX_VALUE gibi bir değerle doldurulmalıdır" (HTML line 946)
- **Category:** misleading
- **Problem:** The text says the ∞ cell behaves correctly under addition "kendiliğinden". The very next box tells students to implement ∞ as `Integer.MAX_VALUE`, which does not: `Integer.MAX_VALUE + w` overflows to a large negative number. An algorithm that adds through such a cell (for example a path-through-k relaxation on the matrix) will then treat a missing edge as a very short path. The note does warn about this overflow later, in 14.4.2. The 14.2.3 passage does not, and taken together the two statements teach an unsafe pattern.
- **Evidence:** In Java, `Integer.MAX_VALUE + 5 == -2147483644`. The note itself says this in 14.4.2: "Integer.MAX_VALUE + 1 Java'da taşma yapar".
- **Reference:** JLS §15.18.2 (integer addition overflow wraps around), https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.18.2
- **Correction:** Add one sentence after the ∞ remark, for example: "Bu yalnız matematiksel ∞ için doğrudur; Java'da ∞ yerine Integer.MAX_VALUE kullanılırsa toplama taşar. Bu yüzden toplamadan önce `if (m[i][k] != INF && …)` denetimi yapılır ya da INF olarak `Integer.MAX_VALUE / 2` veya `long` kullanılır."

Total: 3 (verified 3, suspected 0)

# Java ile Nesne Yönelimli Programlama

## JAVA1

Method: every `<pre class="nt-code">` block (415) was compiled and run with JDK 21.0.3 (snippets wrapped in a class) and compared with the following output block; prose numbers, trace tables and worked examples recomputed with Python/Java; javac messages re-generated. Work files: scratchpad/review/java1/ (res.json, me/, agentA/, agentB/, agentC/). All stated program outputs, javac messages and stack-trace line numbers match JDK 21 except where listed below.

### JAVA1-1. Memory for `int[1080][1920][3]` understated about 3×   [verified] [medium]
- **Location:** Bolum_03_03_Diziler_Ders_Notu.html › 3.3.6.5 Üç ve daha fazla boyut › "int[1080][1920][3] olarak tutulursa 6.220.800 hücre, yaklaşık 25 MB gerekir" (HTML line 1719)
- **Category:** misleading
- **Problem:** 6,220,800 × 4 B ≈ 25 MB holds only for a flat array. A Java `int[1080][1920][3]` is an array of arrays (as the note teaches in 3.3.6.2): 2,073,600 separate `int[3]` objects (≈32 B each with header and padding) plus 1,080 reference arrays of 1,920 entries.
- **Evidence:** JDK 21 heap measurement (used heap before/after allocation, after `System.gc()`): `new int[1080][1920][3]` → 74.8 MB; `new int[1080*1920*3]` → 25.2 MB.
- **Reference:** JLS SE 21 §10, §15.10.2 (multidimensional arrays are arrays of arrays); HotSpot object layout (16-byte array header, 8-byte alignment).
- **Correction:** "…6.220.800 hücre gerekir; öğelerin kendisi yaklaşık 25 MB tutar. Ama Java'da bu yapı 2 milyonu aşkın küçük int[3] dizisinden oluştuğu için başlık ve referanslarla birlikte gerçek bellek yaklaşık 75 MB'tır. Tek boyutlu int[1080 * 1920 * 3] dizisi ise yaklaşık 25 MB tutar."

### JAVA1-2. "Yol kapsama (path coverage)" defined as branch/decision coverage   [verified] [medium]
- **Location:** Bolum_01_04_Akis_Diyagramlari_Ders_Notu.html › 1.4.8.3 Test durumları › Tanım 1.4.11 "Yol kapsama (path coverage), sınamada her karar kutusunun her çıkışının en az bir kez çalıştırılmasıdır." (HTML line 1253); same use at lines 675, 1408 (Özet), 1495 (Kendini Dene), 1438 (Kavram listesi)
- **Category:** technical error
- **Problem:** "Every outcome of every decision executed at least once" is branch (decision) coverage. Path coverage requires every distinct entry-to-exit path; it grows multiplicatively with sequential decisions and is unbounded with loops. Two sequential ifs: 2 tests give branch coverage, 4 are needed for path coverage.
- **Evidence:** Standard definitions; the counter-example above.
- **Reference:** ISTQB Glossary ("branch coverage", "path coverage"); G. J. Myers et al., The Art of Software Testing, 3rd ed., Wiley 2011, ch. 4 (reference, not fetched).
- **Correction:** "Dal (karar) kapsama (branch/decision coverage), sınamada her karar kutusunun her çıkışının en az bir kez çalıştırılmasıdır. Yol kapsama (path coverage) ise baştan sona her farklı yolun çalıştırılmasını ister; döngülü diyagramlarda bu genellikle olanaksızdır." Change "yol kapsama" to "dal kapsama" at lines 675, 1408, 1495, 1438.

### JAVA1-3. Interpreted languages said to detect syntax errors (missing parenthesis) only when the line runs   [verified] [medium]
- **Location:** Bolum_02_01_Programlama_Ders_Notu.html › 2.1.1.4 Derlenen ve yorumlanan diller › "Yanlış yazılmış bir sözcük, eksik bir parantez … Yorumlanan bir dilde ise hatalı bir satır, programın akışı o satıra ulaşana kadar fark edilmez." (HTML line 289); Tablo 2.1.2 "Hatalar … Çoğu ancak o satır çalışınca görülür" (line 283); Şekil 2.1.2 caption "yorumlayıcı kaynak kodu satır satır okur" for Python/JavaScript (line 269)
- **Category:** misleading
- **Problem:** CPython and JavaScript engines parse/compile the whole file before running it; a missing parenthesis anywhere (even in an unreachable branch) stops the program before its first statement. Only run-time errors (NameError, TypeError…) surface when the line executes. "Satır satır okur" is outdated for Python (bytecode) and JS (JIT).
- **Evidence:** Python file `print("basladi")` + unreachable `if random.random() < 0: print("nadir"` → `SyntaxError: '(' was never closed`, "basladi" never printed.
- **Reference:** Python Language Reference §1, §8; docs.python.org/3/glossary.html "bytecode" (reference, not fetched).
- **Correction:** "Yorumlanan bir dilde söz dizimi hataları genellikle program başlamadan bulunur, ama yanlış yazılmış bir değişken adı ya da uyumsuz tipler (NameError, TypeError) ancak o satır çalışınca fark edilir." Table: "tip ve ad hatalarının çoğu ancak o satır çalışınca görülür". Caption: Python önce kendi bytecode'una derlenir, sonra yorumlanır.

### JAVA1-4. break/continue said to act only on the enclosing loop   [verified] [low]
- **Location:** Bolum_01_04_Akis_Diyagramlari_Ders_Notu.html › 1.4.3.2 Yapısal ve yapısal olmayan diyagram › "Java'da sınırlı iki atlama vardır: break ve continue … yalnızca bulundukları döngünün sonuna ya da başına götürür." (HTML line 416); Özet line 1401
- **Category:** technical error
- **Problem:** Java has labeled `break L;` / `continue L;` that leave/continue an outer labeled loop (break also any labeled statement); unlabeled break also exits a switch.
- **Evidence:** JLS 21 §14.15: a break with a label "transfers control out of the labeled statement"; §14.16 likewise for continue.
- **Reference:** JLS SE 21 §14.15, §14.16.
- **Correction:** "Etiketsiz break ve continue yalnız içinde bulundukları döngüye (break ayrıca switch'e) etki eder; etiketli biçimleri (break dis;) dış bir döngüden çıkabilir, ama yine yalnız çevreleyen bir yapının sonuna ya da başına atlar; goto gibi rastgele bir yere gidemez."

### JAVA1-5. switch selector types listed as in pre-Java-21   [verified] [low]
- **Location:** Bolum_03_01_Kontrol_Yapilari_Ders_Notu.html › 3.1.4.5 switch kuralları › "byte, short, char, int, bunların sarmalayıcıları …, String ve enum olabilir" (HTML line 849) and Özet (line 1746); Bolum_02_02_Soz_Dizimi_Kurallari_Ders_Notu.html › Tablo 2.2.24 "int, char, String, enum" (line 1771) and line 1783
- **Category:** outdated
- **Problem:** The notes target JDK 21, where pattern matching for switch (JEP 441) is final: any reference type may be the selector when type patterns / `case null` are used. The exclusion of long/float/double/boolean primitives remains correct.
- **Evidence:** `Object o = "abc"; switch (o) { case String s: System.out.println("String " + s.length()); break; default: }` compiles and prints `String 3` on JDK 21.0.3.
- **Reference:** JLS SE 21 §14.11.1; JEP 441.
- **Correction:** Add: "Bu liste sabit case etiketleri içindir. Java 21'den beri tip kalıplarıyla (case String s) her referans tipi seçici olabilir; long, float, double ve boolean ilkel tipleri ise yine kullanılamaz."

### JAVA1-6. "switch ifadesi" defined as the arrow-label form   [verified] [low]
- **Location:** Bolum_03_01_Kontrol_Yapilari_Ders_Notu.html › 3.1.4.7 switch ifadesi › Tanım 3.1.9 "switch ifadesi (switch expression), ok (->) etiketleri kullanan ve bir değer üreten switch biçimidir" (HTML line 907); Özet line 1747; Bolum_02_02 Tablo 2.2.24 (line 1772)
- **Category:** misleading
- **Problem:** Expression-vs-statement and arrow-vs-colon labels are independent. A switch expression may use colon labels with `yield` (with fall-through); the arrow form can also be a statement (as line 928 itself shows).
- **Evidence:** `String m = switch (ay) { case 3: case 4: case 5: yield "Ilkbahar"; default: yield "Diger"; };` compiles on JDK 21 and prints `Ilkbahar` for ay = 4.
- **Reference:** JLS SE 21 §15.28, §14.11.1; JEP 361.
- **Correction:** "switch ifadesi (switch expression), bir değer üreten switch biçimidir; değer ok (->) kolunun sağındaki ifadeyle ya da yield ile verilir. Ok etiketleri (case 3, 4, 5 ->) aşağı düşmeyi ortadan kaldırır ve hem ifade hem deyim olarak kullanılabilir."

### JAVA1-7. Math.round described as "0,5 ekleyip aşağı yuvarlar"   [verified] [low]
- **Location:** Bolum_02_02_Soz_Dizimi_Kurallari_Ders_Notu.html › 2.2.4.8 Örtük ve açık dönüşüm › "Yöntem, sayıya 0,5 ekleyip aşağı yuvarlar." (HTML line 1317); Bolum_03_02_Fonksiyonlar_Ders_Notu.html › 3.2.8.3 Math sınıfı › "Metot sayıya 0,5 ekleyip aşağı yuvarlar." (HTML line 1260)
- **Category:** technical error
- **Problem:** floor(x + 0.5) was the Java 6 spec; since Java 7 Math.round returns the closest long, ties toward +∞. They differ where x + 0.5 is rounded.
- **Evidence:** JDK 21: `Math.round(0.49999999999999994)` → 0; `(long) Math.floor(0.49999999999999994 + 0.5)` → 1. The note's examples (2.5→3, −2.5→−2, −2.6→−3, 9.75→10) are correct.
- **Reference:** Java SE 21 API, java.lang.Math.round(double); JDK-6430675.
- **Correction:** "Yöntem en yakın tam sayıyı verir; tam yarıda kalan değerler artı sonsuza doğru yuvarlanır (2.5 → 3, −2.5 → −2)."

### JAVA1-8. Iterative Hanoi said to require an explicit stack   [verified] [low]
- **Location:** Bolum_03_05_Ozyineleme_Ders_Notu.html › 3.5.6.4 Özyineleme mi döngü mü? › "Hanoi gibi ağaç özyinelemelerinde ise döngülü sürüm, çağrı yığınının işini kendi tuttuğu bir yığın veri yapısıyla taklit etmek zorundadır" (HTML line 1158)
- **Category:** inconsistency
- **Problem:** Hanoi has a well-known stack-free iterative solution (alternate: move smallest disk cyclically, direction by parity of n; then the only legal other move). The note itself says so at line 963 ("Döngüyle yazılmış Hanoi çözümleri bu tür gözlemlere dayanır").
- **Evidence:** Comparison with line 963; standard algorithm.
- **Reference:** P. Buneman, L. Levy, "The Towers of Hanoi problem", Information Processing Letters 10(4–5), 1980 (reference, not fetched).
- **Correction:** "Ağaç özyinelemelerinin döngülü sürümü genellikle çağrı yığınının işini kendi tuttuğu bir yığınla taklit eder ve kod uzar (Hanoi için yığınsız, gözleme dayalı özel bir döngülü çözüm de vardır, ama özyinelemeli sürümden çok daha az açıktır)."

### JAVA1-9. "`i <= uzunluk / 2` sonucu değiştirmez" false for the empty string   [verified] [low]
- **Location:** Bolum_03_05_Ozyineleme_Ders_Notu.html › 3.5.6.3 Döngüye çevirme › Sık yapılan hata › "İlk yazım sonucu değiştirmez ama gereksiz bir tur ekler." (HTML line 1134)
- **Category:** code
- **Problem:** For `""` the `<=` loop runs once with i = 0 and calls `s.charAt(0)`.
- **Evidence:** JDK 21: `java.lang.StringIndexOutOfBoundsException: Index 0 out of bounds for length 0`; the `<` version returns true.
- **Reference:** Java SE 21 API, String.charAt.
- **Correction:** "İlk yazım çoğu girdide sonucu değiştirmez ama gereksiz bir tur ekler; boş dizgide ise charAt(0) çağrılır ve StringIndexOutOfBoundsException fırlatılır."

### JAVA1-10. Stack-overflow depth in Figure 3.5.6 contradicts the text   [suspected] [low]
- **Location:** Bolum_03_05_Ozyineleme_Ders_Notu.html › 3.5.4.2 Sonsuz özyineleme › Şekil 3.5.6 "Şekildeki ölçümde sınır ≈ 10.200 çağrıda aşılmıştır" (HTML lines 599–600) vs. "beş ölçümde taşma 18.487 ile 18.822 çağrı arasında oldu" (line 603)
- **Category:** inconsistency
- **Problem:** Same program, default settings, numbers differ by ~2×.
- **Evidence:** JDK 21, Windows, default stack: `toplam(0)` overflowed at depth 18,099 — agrees with the text, not the figure. Suspected because the figure may come from an unstated setting.
- **Reference:** Measurement.
- **Correction:** Figure label/caption "≈ 18.500 çağrı", or state the -Xss setting used.

### JAVA1-11. Off-page connector pentagon attributed to ISO 5807; "Belge" called an old name   [suspected] [low]
- **Location:** Bolum_01_04_Akis_Diyagramlari_Ders_Notu.html › 1.4.2.3 Diğer semboller › "ISO 5807'de başka semboller de vardır … Sayfa dışı bağlantı: Ucu aşağı bakan beşgen" (HTML lines 295, 301); line 254 "eski ad"
- **Category:** reference
- **Problem:** ISO 5807:1985 has one connector symbol (circle) for on- and off-page continuation; the downward pentagon comes from the ANSI/IBM template tradition. "Document" is the current ISO 5807 name, not an old one. Suspected: standard not fetched.
- **Evidence:** ISO 5807 symbol list (recalled).
- **Reference:** ISO 5807:1985 §9–10 (reference, not fetched).
- **Correction:** "Sayfa dışı bağlantı (ISO 5807'de ayrı bir sembol yoktur, çember kullanılır; beşgen biçim ANSI/IBM geleneğinden gelir)"; drop "eski" at line 254.

### JAVA1-12. Halting problem as stated attributed directly to Turing 1936   [verified] [low]
- **Location:** Bolum_01_02_Hesaplama_ve_Hesaplamali_Dusunme_Ders_Notu.html › 1.2.5.4 Hesaplanabilirlik ve durma problemi › "Turing'in 1936 makalesinin asıl şaşırtıcı sonucu … durma problemidir … Turing bu soruyu her program için doğru yanıtlayan bir algoritmanın olamayacağını kanıtladı." (HTML line ~839)
- **Category:** reference
- **Problem:** Turing 1936 proved undecidability of related problems (whether a machine is "circle-free", whether it ever prints a given symbol) and of the Entscheidungsproblem. The halting formulation and the name "halting problem" come later (M. Davis, 1952/1958). The result is equivalent, so this is a history precision only.
- **Evidence:** Turing 1936, §8; Davis, Computability and Unsolvability (1958).
- **Reference:** A. M. Turing, "On Computable Numbers…", Proc. LMS 42 (1936); B. J. Copeland, The Essential Turing (2004), p. 40 (reference, not fetched).
- **Correction:** "Turing 1936'da, bir makinenin belirli bir davranışı gösterip göstermeyeceğine her makine için karar veren bir algoritmanın olamayacağını kanıtladı. Bu sonucun bugün en bilinen biçimi durma problemidir (adı sonradan, 1950'lerde verildi)."

### JAVA1-13. Head First Java 3rd edition cited without its third author   [verified] [low]
- **Location:** Bolum_02_01_Programlama_Ders_Notu.html › 2.1.15 Kaynaklar › "K. Sierra ve B. Bates, Head First Java, 3. baskı, O'Reilly, 2022." (HTML line 1490)
- **Category:** reference
- **Problem:** The 3rd edition is by Kathy Sierra, Bert Bates and Trisha Gee; Bolum_01_04 (line 1517) already lists all three.
- **Evidence:** O'Reilly catalogue, ISBN 9781491910771.
- **Reference:** oreilly.com/library/view/head-first-java/9781492091646 (reference, not fetched).
- **Correction:** "K. Sierra, B. Bates ve T. Gee, Head First Java, 3. baskı, O'Reilly, 2022."

Total: 13 (verified 11, suspected 2)

## JAVA2

Method: all 751 code blocks were extracted and compiled with JDK 21.0.3; runnable ones were run and their output compared with the stated output or compiler message. 229 outputs matched exactly (after resolving dependencies on classes defined earlier in the same note). Every remaining mismatch was explained by: stdin/file/network/GUI dependencies; output blocks that by design combine several programs ('notun programı'); nondeterministic thread or Random runs; or fragments. None of them showed a code error. The compiler messages that could be reproduced matched javac 21 verbatim. Prose, tables, figures and traces were read in full and recomputed.

### JAVA2-1. The state diagram sends a notified or timed-out waiter straight back to RUNNABLE. It actually passes through BLOCKED.   [verified] [medium]
- **Location:** Bolum_10_Is_Parcaciklari › 10.3.2 Durum diyagramı › Şekil 10.7 "wait(), join() ⇄ notify(), iş biter … sleep(ms), wait(ms) ⇄ süre dolar" (HTML line 520–521) and the text "Üç bekleme durumunun her birinden ise yeniden RUNNABLE'a dönülür: kilit boşalınca, beklenen olay olunca ya da süre dolunca." (HTML line 524). Table 10.3, "BLOCKED … synchronized blok ya da metoda girmek için monitör kilidini bekliyor" (line 505), and line 515, "BLOCKED yalnız bir monitör kilidini beklemektir: iş parçacığı bir synchronized bloğa girmek ister", have the same gap.
- **Category:** misleading / inconsistency
- **Problem:** After notify()/notifyAll(), or when wait(ms) times out, the thread must re-acquire the monitor before it can return from wait(). During that time it is BLOCKED, not RUNNABLE. Thread.State.BLOCKED is documented as waiting "to enter a synchronized block/method or reenter a synchronized block/method after calling Object.wait". The diagram and line 524 teach a direct WAITING → RUNNABLE transition on notify. Table 10.3 and line 515 restrict BLOCKED to *entering* a synchronized block. The same note later says the correct thing: Fig. 10.21 says "uyanan, kilidi yeniden almak için sıraya girer", and Örnek 10.15 says "notify gelip kilidi yeniden almaya çalışırken ise BLOCKED olur". So the note contradicts itself.
- **Evidence:** In JDK 21 a thread waits on `k`. main then runs `synchronized(k){ k.notify(); Thread.sleep(200); print(t.getState()); }`. Output: `bekliyor: WAITING` / `notify sonrası, kilit main'de: BLOCKED` / `TERMINATED`.
- **Reference:** Java SE 21 API, `java.lang.Thread.State.BLOCKED` and `Object.wait()` ("The thread then waits until it can re-obtain ownership of the monitor"). Reference (not fetched).
- **Correction:** In Fig. 10.7, label the WAITING/TIMED_WAITING exit for wait() as "notify()/süre dolar → BLOCKED (kilidi yeniden almak için) → RUNNABLE". Keep the direct → RUNNABLE arrow only for join()/sleep()/park. Change line 524 to: "… beklenen olay olunca ya da süre dolunca yeniden RUNNABLE'a dönülür; wait()'ten uyanan iş parçacığı ise önce monitörü yeniden almak için BLOCKED olur." Change the BLOCKED row of Table 10.3 to "…monitöre girmek ya da wait()'ten sonra monitöre yeniden girmek için kilidi bekliyor".

### JAVA2-2. String-literal sharing is described as an implementation detail; it is a language guarantee   [verified] [medium]
- **Location:** Bolum_04_01_Nesneler_ve_Siniflar_Ders_Notu.html › 4.1.8 Nesneleri karşılaştırma: == ve equals › "İki metin sabiti == ile karşılaştırıldığında bazen true görülmesi … Bu bir kural değil, bir gerçekleme ayrıntısıdır" (HTML line 1750)
- **Category:** technical error / misleading
- **Problem:** JLS §3.10.5 guarantees that a string literal always refers to the same `String` instance, and that literals (and, more generally, compile-time constant strings) with the same content are interned and share one instance across classes and packages. So `"Java" == "Java"` is *always* true, not "sometimes", and it is a rule of the language, not an implementation detail. What is not guaranteed is identity for strings computed at run time (`new String(...)`, `Scanner.next()`, non-constant concatenation). The conclusion "compare strings with equals" is right, but the stated reason is wrong.
- **Evidence:** JDK 21: `System.out.println("Java" == "Java");` → `true` (always). JLS 21 §3.10.5 text: "a string literal always refers to the same instance of class String … string literals … are 'interned' so as to share unique instances, using the method String.intern".
- **Reference:** JLS SE 21 §3.10.5 (String Literals), §15.29 (constant expressions); `String.intern()` Javadoc.
- **Correction:** "İki metin sabiti == ile karşılaştırıldığında true görülür, çünkü Java aynı içerikli metin sabitlerini (ve derleme zamanı sabiti olan metinleri) tek bir nesne olarak saklar; bu dil tanımının bir kuralıdır (JLS §3.10.5). Ama çalışma sırasında üretilen metinler (klavyeden okunan, new String ile ya da değişkenlerle birleştirilerek oluşturulan) için böyle bir garanti yoktur; bu yüzden metinler her zaman equals ile karşılaştırılır."

### JAVA2-3. Records are presented as fully immutable and as an example of all immutable-class rules; they are only shallowly immutable   [verified] [medium]
- **Location:**
  - Bolum_04_01 › 4.1.10.1 Kayıt (record) › Tanım 4.1.18 "Kaydın bütün alanları private final'dır ve değiştirici metodu yoktur; bu yüzden nesneleri değiştirilemez (immutable)" (HTML line 1921); Tablo 4.1.19 "Kayıt (record) — Nesneleri değiştirilemez" (line 2305); 4.1.14 "Kayıt değiştirilemezdir" (line 2686); Özet "Kayıt değiştirilemez veri sınıfıdır" (line 2708).
  - Bolum_04_02 › 4.2.4.5 › "Alan hem private hem final olduğu için kayıt, değiştirilemez sınıfın hazır bir örneğidir" (line 929); 4.2.7.3 › "String ve record bu kuralların hazır örnekleridir" (line 1576).
- **Category:** misleading / inconsistency
- **Problem:** A record's component fields are `private final`, but that makes it only *shallowly* immutable (JEP 395 uses exactly this term). If a component is a mutable object (array, `List`, `StringBuilder`, a mutable class), its state can be changed through the accessor or through the reference the caller passed in, because the generated canonical constructor and accessors do **not** make defensive copies. This is precisely the "sızan referans" problem that note 4.2 itself teaches in 4.2.7.1. The 4.2 sentence at line 1576 is directly contradicted by rule 5 in the list just above it ("Değiştirilebilir alanlar varsa savunmacı kopya yapılır"): records do not do this automatically.
- **Evidence:** JDK 21: `record P(int[] a){}  P p = new P(new int[]{1}); p.a()[0] = 99; System.out.println(p.a()[0]);` → `99`.
- **Reference:** JEP 395 "Records" (JDK 16): "records are … shallowly immutable"; JLS SE 21 §8.10; J. Bloch, *Effective Java* 3rd ed., Item 50 (defensive copies).
- **Correction:** Tanım 4.1.18: "…Kaydın bütün alanları private final'dır ve değiştirici metodu yoktur; bu yüzden bileşenleri ilkel tipler ya da String gibi değiştirilemez tiplerse nesneleri değiştirilemezdir. Bileşen bir dizi ya da liste gibi değiştirilebilir bir nesneyse kayıt yalnızca 'sığ' olarak değiştirilemezdir; o nesnenin içi değiştirilebilir." Tablo 4.1.19: "Alanları final'dır (sığ değiştirilemezlik)". 4.2 line 929: "…kayıt, bileşenleri değiştirilemez tiplerden oluştuğunda değiştirilemez sınıfın hazır bir örneğidir." 4.2 line 1576: "String bu kuralların hazır bir örneğidir. record ilk dört kuralı kendiliğinden sağlar; değiştirilebilir bileşenler için savunmacı kopya kısa yapıcıda elle yazılmalıdır."

### JAVA2-4. `<local2>` is not caused by missing `-g`; it is the compiler's synthetic for-each variable   [verified] [medium]
- **Location:** Bolum_06_Istisnalar_Ders_Notu.html › 6.11.2 › Örnek 6.11 › "Değişken adı yerine <local2> görünür, çünkü program -g olmadan derlenmiştir." (HTML line 2313)
- **Category:** misleading
- **Problem:** The NPE comes from the enhanced `for (int n : notlar)`. javac turns this into a hidden local array variable (slot 2), and the helpful NPE message names that variable. Because the variable is compiler-generated, it is never in the LocalVariableTable. So the message reads `"<local2>"` even when the class is compiled with `-g`. The note says `-g` would show the real name. That contradicts the rule it gives earlier (lines 1423, 2248), where `-g` does fix `<localN>` / `<parameterN>`. A student who recompiles with `-g` will still see `<local2>`.
- **Evidence:** I compiled the exact `Okul` program with `javac -g Okul.java` and ran `java Okul`. Output: `Exception in thread "main" java.lang.NullPointerException: Cannot read the array length because "<local2>" is null  at Okul.ortalama(Okul.java:14) ...`. This is identical to the note's output without `-g`.
- **Reference:** JEP 358 "Helpful NullPointerExceptions" (local names come only from the LocalVariableTable; otherwise `<localN>`). Reference not fetched.
- **Correction:** "Değişken adı yerine <local2> görünür: for-each döngüsü diziyi derleyicinin ürettiği adsız bir yerel değişkene kopyalar ve bu değişkenin adı -g ile derlense bile sınıf dosyasında yoktur. notlar.length satırında (17) aynı hata 'because "notlar" is null' biçiminde, -g ile derlenince adıyla görünürdü."

### JAVA2-5. `jdb -attach 5005` does not work on Windows with the socket agent shown   [verified] [medium]
- **Location:** Bolum_07_Test_ve_Hata_Ayiklama_Ders_Notu.html › 7.6.5 Komut satırında hata ayıklama: jdb › "Ardından jdb -attach 5005 komutu ya da bir IDE bu kapıya bağlanır." (HTML line 1410)
- **Category:** technical error
- **Problem:** `jdb -attach <address>` uses the platform's default attaching connector. On Windows that connector is shared memory (`dt_shmem`), not sockets. So with `-agentlib:jdwp=transport=dt_socket,...,address=5005`, the command `jdb -attach 5005` fails, and so does `jdb -attach localhost:5005`. Every other run in the note was done on Windows. The command does work on Linux/macOS.
- **Evidence:** I started `java -agentlib:jdwp=transport=dt_socket,server=y,suspend=n,address=5005 Bekle` and ran `jdb -attach 5005`. Result: `java.io.IOException: shmemBase_attach failed: The system cannot find the file specified at ...SharedMemoryTransportService.attach0`. The same error came from `jdb -attach localhost:5005`. Then I ran `jdb -connect com.sun.jdi.SocketAttach:hostname=localhost,port=5006` against a socket-agent JVM. It attached and listed threads.
- **Reference:** JDK 21 Tool Specifications, "jdb" (`-attach` uses the default connector; `-connect` selects one). Reference not fetched.
- **Correction:** "Ardından jdb -connect com.sun.jdi.SocketAttach:hostname=localhost,port=5005 komutu (Linux ve macOS'ta kısaca jdb -attach 5005) ya da bir IDE bu kapıya bağlanır."

### JAVA2-6. "The primary key number is never given to another row" contradicts SQLite's documented reuse of ids, which the note itself demonstrates later.   [verified] [medium]
- **Location:** Bolum_11_Veri_Tabani_Programlama › 11.1.4 İlişkisel model › "Bu yüzden her satıra yalnız onu tanımlayan bir numara verilir. Bu numara değişmez ve başka bir satıra verilmez." (HTML line 323)
- **Category:** inconsistency / technical error
- **Problem:** The chapter's tables use plain `INTEGER PRIMARY KEY` without AUTOINCREMENT. In SQLite such a key reuses the id of a deleted maximum row. The note demonstrates exactly this in Table 11.20 (line 1687, "3 (en büyük id + 1)"), in line 1693 ("En büyük numara silinirse o numara yeniden kullanılır"), in Örnek 11.2 (line 2031, "silinen numara yeniden kullanılmıştır") and in the summary (line 2147). So the general statement in 11.1.4 is false for the very tables the chapter builds. Line 534 ("Birincil anahtar bir kez verildikten sonra değişmez") is fine. The "başka bir satıra verilmez" clause is the problem.
- **Evidence:** The note's own runs at lines 1673–1676 and 2031. SQLite documentation, "SQLite Autoincrement": without AUTOINCREMENT, "the ROWID chosen for the new row is at least one larger than the largest ROWID that has ever before existed … [if] the largest ROWID [is deleted] … ROWIDs from previously deleted rows might be reused".
- **Reference:** https://www.sqlite.org/autoinc.html. Reference (not fetched).
- **Correction:** "Bu numara değişmez; aynı anda iki satırda bulunamaz. (SQLite'ta AUTOINCREMENT kullanılmazsa silinen en büyük numara yeni bir satıra yeniden verilebilir; bkz. 11.8.1.)"

### JAVA2-7. instanceof definition says it never compiles without an inheritance relation; false for interfaces   [verified] [low]
- **Location:** Bolum_04_04_Cok_Bicimlilik_Ders_Notu.html › 4.4.3.5 instanceof ile güvenli dönüşüm › Tanım 4.4.8 "Referansın bildirilen tipiyle Tur arasında hiçbir kalıtım ilişkisi yoksa ifade derlenmez." (HTML line 603)
- **Category:** misleading
- **Problem:** The definition is stated without qualification. A reference of a non-final class type can always be tested against an interface type, even if the two have no inheritance relation, because some subclass might implement the interface (JLS 15.20.2 / 5.5: the instanceof test is a compile-time error only if the cast would be). The same note says in 4.4.6.1 (HTML line 1318) that interfaces give the same polymorphism. So the rule as written teaches something false for the interface case the note itself raises. The class-only rule at HTML line 550 is correctly limited with "Sınıflar için kural…", but this definition is not limited.
- **Evidence:** `class Hayvan {} interface SesCikarabilen {}` … `new Hayvan() instanceof SesCikarabilen` compiles with JDK 21 javac and prints `false`.
- **Reference:** JLS SE 21 §15.20.2 (instanceof), §5.5 (Casting Contexts, reference type rules for non-final class S and interface T).
- **Correction:** "Referansın bildirilen tipi ile Tur iki sınıfsa ve biri ötekinin alt tipi değilse ifade derlenmez. (Tur bir arayüzse ve bildirilen tip final olmayan bir sınıfsa ifade derlenir, çünkü bir alt sınıf o arayüzü uygulayabilir.)"

### JAVA2-8. "All interface methods are public" contradicts the private interface methods taught in the same note   [verified] [low]
- **Location:** Bolum_04_05_Soyut_Siniflar_ve_Arayuzler_Ders_Notu.html › 4.5.3.1 Arayüz bir sözleşmedir › rules list "Arayüzdeki metotlar, public yazılsın ya da yazılmasın public'tir." (HTML line 658). Also in the summary: "Metotları örtük public abstract, alanları public static final'dır" (HTML line 3020)
- **Category:** inconsistency
- **Problem:** Since Java 9, interfaces can declare `private` (and `private static`) methods. The next bullet (HTML line 659) and section 4.5.5.4 / Table 4.5.10 (HTML lines 1576–1621) teach exactly this. Table 4.5.11 (HTML line 1765) words it correctly as "Üyeler örtük public (private yardımcılar hariç)". The rule at HTML line 658 and the summary at HTML line 3020 state it without that exception. The summary also says every method is implicitly `abstract`, which is wrong for default, static and private methods.
- **Evidence:** JLS 9.4: "A method in the body of an interface may be declared public or private … If no access modifier is given, the method is implicitly public." The note's own `private String baslik()` example (HTML line 1583) compiles.
- **Reference:** JLS SE 21 §9.4; JEP 213 (Java 9, private interface methods).
- **Correction:** Line 658: "Arayüzdeki metotlar private yazılmadıkça (Java 9+) public'tir; public yazılmasa da public sayılır." Summary line 3020: "Gövdesiz metotları örtük public abstract, alanları public static final'dır;"

### JAVA2-9. Erasure section says the compiler-inserted cast can "never" fail   [verified] [low]
- **Location:** Bolum_04_05_Soyut_Siniflar_ve_Arayuzler_Ders_Notu.html › 4.5.8.5 Tip silme › "Tip denetimi geçtiği için bu dönüşüm hiçbir zaman başarısız olmaz." (HTML line 2108)
- **Category:** misleading
- **Problem:** The cast that javac inserts at `String s = k.al();` fails with ClassCastException after heap pollution. Heap pollution happens through raw types, unchecked casts, or generic varargs, and in each case the code compiles with only an unchecked warning. The guarantee only holds if the whole program compiles without unchecked warnings (JLS 4.12.2). The absolute "hiçbir zaman" is therefore false. The same chapter series already describes how erasure lets the JVM miss such errors (4.4.3.6).
- **Evidence:** `Kutu<String> k = new Kutu<>(); Kutu ham = k; ham.koy(42); String s = k.al();` compiles with an unchecked warning on JDK 21. At run time it throws `ClassCastException: class java.lang.Integer cannot be cast to class java.lang.String` at the `k.al()` line, which is the compiler-inserted cast.
- **Reference:** JLS SE 21 §4.12.2 (heap pollution), §5.1.9 (unchecked conversion); Bloch, Effective Java 3rd ed., Item 27 "Eliminate unchecked warnings".
- **Correction:** "Programda denetimsiz (unchecked) uyarı yoksa tip denetimi bu dönüşümün başarısız olmayacağını güvenceye alır; ham tip ya da denetimsiz dönüşüm kullanılırsa (yığın kirlenmesi) aynı dönüşüm ClassCastException fırlatabilir."

### JAVA2-10. "At most ~20 comparisons per operation" is wrong for PriorityQueue.poll   [verified] [low]
- **Location:** Bolum_05_Koleksiyonlar_Ders_Notu.html › 5.3.2 PriorityQueue ve ikili yığın › "Bir milyon öğeli bir yığında bile her işlem en çok 20 kadar karşılaştırma yapar." (HTML line 1150)
- **Category:** complexity
- **Problem:** The O(log n) claim is correct, but the constant is wrong for removal. Sift-up (add) does one comparison per level, so at most about log₂ n ≈ 19–20 comparisons. Sift-down (poll) does two comparisons per level: it compares the two children, then compares the smaller child with the moved element. So poll needs up to about 2·log₂ n ≈ 38–40 comparisons on 10⁶ elements. The sentence applies one bound to both operations.
- **Evidence:** I filled a JDK 21 PriorityQueue with 1,000,000 random ints and used a counting Comparator. Over 1000 operations: max comparisons per add = 19, max per poll = 38.
- **Reference:** Java SE 21 source `java.util.PriorityQueue.siftDownComparable/siftDownUsingComparator`; Cormen et al., CLRS 3rd ed., §6.2 (MAX-HEAPIFY does a constant number of comparisons per level, ≈2).
- **Correction:** "Bir milyon öğeli bir yığında bile add en çok 20 kadar, poll ise (her düzeyde iki karşılaştırma yaptığı için) en çok 40 kadar karşılaştırma yapar."

### JAVA2-11. "Inner class" definition contradicts JLS terminology and the note's own static-nested example   [verified] [low]
- **Location:** Bolum_04_01 › 4.1.11 İç sınıflar › Tanım 4.1.20 "İç sınıf (inner class), başka bir sınıfın içinde tanımlanan sınıftır. İç sınıf, dış sınıfın alanlarına ve metotlarına, private olanlar dahil, doğrudan erişebilir." (HTML line 2053); "Nerede tanımlandığına göre dört tür iç sınıf vardır" (line 2056); Tablo 4.1.17 "static iç sınıf" (line 2063); Özet (line 2709).
- **Category:** technical error / inconsistency
- **Problem:** In the JLS a class declared inside another class is a *nested* class; an *inner* class is a nested class that is not explicitly or implicitly `static` (JLS §8.1.3). A static nested class is therefore not an inner class, and the English term "static inner class" is a known misnomer. The definition also says that an inner class can access the outer class's fields "doğrudan", but four paragraphs later (line 2089–2100) the note shows that a static nested class cannot read an instance field of the outer class (`non-static variable sayi cannot be referenced from a static context`). The definition as written is false for one of the four kinds it introduces.
- **Evidence:** JLS SE 21 §8.1.3: "An inner class is a nested class that is not explicitly or implicitly static." The note's own `IcStaticDisAlan` compile error.
- **Reference:** JLS SE 21 §8.1.3, §8.5.1; Oracle Java Tutorials, "Nested Classes" ("Non-static nested classes are called inner classes").
- **Correction:** "İç içe sınıf (nested class), başka bir sınıfın içinde tanımlanan sınıftır. static olmayan iç içe sınıflara iç sınıf (inner class) denir; bunlar bir dış nesneye bağlıdır ve dış sınıfın private olanlar dahil bütün üyelerine doğrudan erişebilir. static iç içe sınıf (static nested class) ise dış sınıfın private üyelerine erişebilir, ama bir dış nesneye bağlı olmadığı için yalnızca static üyelere doğrudan ulaşır." In the table/summary, "static iç sınıf" → "static iç içe sınıf (static nested class)".

### JAVA2-12. Anonymous classes are said to implement only an interface or an abstract class   [verified] [low]
- **Location:** Bolum_04_01 › 4.1.11 › Tablo 4.1.17, row "Anonim iç sınıf": "Tanımlandığı yerde tek nesne; bir arayüzü ya da soyut sınıfı uygular" (HTML line 2066)
- **Category:** technical error
- **Problem:** An anonymous class can extend any non-final class, including a concrete one (e.g. `new Thread() { … }`, `new Object() { … }`); JLS §15.9.5 only requires that the named class not be final or sealed/an enum. The prose at line 2249 hedges with "Genellikle", but the table states it as the rule.
- **Evidence:** JDK 21 compiles and runs `Object o = new Object(){ public String toString(){ return "anon of concrete"; } };` → prints `anon of concrete`.
- **Reference:** JLS SE 21 §15.9.5 (Anonymous Class Declarations).
- **Correction:** "Tanımlandığı yerde tek nesne; bir arayüzü uygular ya da (final olmayan) bir sınıfı genişletir; çoğunlukla bir arayüz ya da soyut sınıf için kullanılır."

### JAVA2-13. Static initializers are said to run when the class is *loaded*; they run when it is *initialized*   [verified] [low]
- **Location:** Bolum_04_01 › 4.1.4.4 › Tanım 4.1.10 "Sınıfa ait ilklendirici (static { ... }), sınıf belleğe ilk kez yüklenirken yalnızca bir kez çalışır" (HTML line 930); Örnek 4.1.1 explanation "A sınıfı … program başlarken yüklenmez; ilk new A() ifadesinde yüklenir. O anda static blok bir kez çalışır" (line 1021); Tablo 4.1.5 "Sınıf belleğe yüklenirken, bir kez" (line 812); also lines 866 and 993.
- **Category:** misleading
- **Problem:** Loading and initialization are different phases (JLS §12.2 vs §12.4). Static initializers and static field initializers run at class *initialization*, which happens at the first active use (instance creation, static method call, non-constant static field access…). A class can be loaded long before that, without its static block running (e.g. `A.class`, `Class.forName("A", false, loader)`, `new A[2]`), and a JVM is free to load classes eagerly. The explanation in Örnek 4.1.1 attributes the output order to loading time, which is not what the language guarantees. Note 4.3 (line 874) already uses the correct word "başlatma".
- **Evidence:** JDK 21: `Class.forName("A", false, …)` prints `loaded A`, then `new A[2]` → `array ok`; only `new A()` prints `A static`.
- **Reference:** JLS SE 21 §12.2 (Loading), §12.4.1 (When Initialization Occurs).
- **Correction:** Replace "belleğe (ilk kez) yüklenirken" with "ilk kez başlatılırken (initialization), yani sınıf ilk kez etkin olarak kullanıldığında: ilk nesnesi oluşturulduğunda, bir static metodu çağrıldığında ya da sabit olmayan bir static alanı kullanıldığında". In Örnek 4.1.1: "…A sınıfı main başlarken başlatılmaz; ilk new A() ifadesinde başlatılır ve o anda static blok bir kez çalışır."

### JAVA2-14. A final field is said to be assignable only at its declaration or in a constructor   [verified] [low]
- **Location:** Bolum_04_01 › 4.1.4.3 Alan tanımları ve final › "final ile tanımlanan alana değer yalnızca bir kez verilir … Değer ya tanım satırında ya da yapıcıda verilir." (HTML line 907)
- **Category:** technical error
- **Problem:** A blank `final` instance field may also be assigned in an instance initializer block, and a blank `static final` field in a `static { }` block (JLS §8.3.1.2, §16.8–16.9). The note introduces initializer blocks in the very next subsection, so the either/or statement becomes inconsistent with what follows.
- **Evidence:** JDK 21 compiles and runs `public class F { final int k; { k = 5; } … }` → prints `5`.
- **Reference:** JLS SE 21 §8.3.1.2 (final Fields), §16.9.
- **Correction:** "Değer tanım satırında, bir ilklendirici bloğunda ya da yapıcıda (her yapıcıda tam olarak bir kez) verilir."

### JAVA2-15. Field initializers are said to be copied into *every* constructor   [verified] [low]
- **Location:** Bolum_04_03_Kalitim_Ders_Notu.html › 4.3.3.6 Kalıtımda ilklendirme sırası › "Derleyici, alan bildirimlerindeki atamaları her yapıcının içine, super(...) çağrısından hemen sonraya yerleştirir." (HTML line 884)
- **Category:** inconsistency / technical error
- **Problem:** javac places instance variable initializers and instance initializer blocks only into constructors that begin with an explicit or implicit `super(...)` call, not into constructors that begin with `this(...)`; otherwise they would run more than once per object. The note itself says this correctly in Örnek 4.3.3 a few lines later ("Örnek bloğu B()'de değil, yalnız super(...) çağıran yapıcıda … çalışır", line 932) and in 4.1 (line 1656), so the "her yapıcının" sentence contradicts both.
- **Evidence:** JLS §12.5 step 3 vs step 4: initializers are executed only when the constructor does not begin with `this(...)`. The note's own Örnek 4.3.3 output `As Bs Ab A Bb B0 B` (Bb printed once) confirms this.
- **Reference:** JLS SE 21 §12.5 (Creation of New Class Instances).
- **Correction:** "Derleyici, alan bildirimlerindeki atamaları ve örnek ilklendirici bloklarını super(...) ile (açıkça ya da gizlice) başlayan her yapıcının içine, super(...) çağrısından hemen sonraya yerleştirir; this(...) ile başlayan yapıcılara koymaz."

### JAVA2-16. Helpful NPE messages are on by default only from Java 15   [verified] [low]
- **Location:** Bolum_06_Istisnalar_Ders_Notu.html › 6.7.2 NullPointerException › "Java 14'ten beri açıklayıcı ileti hangi işlemin neden yapılamadığını söyler." (HTML line 1423)
- **Category:** outdated / technical error
- **Problem:** JEP 358 shipped in JDK 14 but was disabled by default. It had to be switched on with `-XX:+ShowCodeDetailsInExceptionMessages`. JDK 15 made it the default (JDK-8233014). On a plain Java 14 run, the message is still just `java.lang.NullPointerException`.
- **Evidence:** JEP 358 text: the feature is "initially" off and enabled by the flag. JDK 15 release notes: "Helpful NullPointerExceptions are now enabled by default."
- **Reference:** https://openjdk.org/jeps/358; JDK 15 release notes, JDK-8233014. Reference not fetched.
- **Correction:** "Java 14'te gelen (yalnız -XX:+ShowCodeDetailsInExceptionMessages ile açılan) ve Java 15'ten beri varsayılan olarak açık olan açıklayıcı ileti …"

### JAVA2-17. jconsole is a graphical tool, not a command-line tool   [verified] [low]
- **Location:** Bolum_07_Test_ve_Hata_Ayiklama_Ders_Notu.html › 7.7.11 › "Komut satırında benzer bilgiyi veren araçlar jps, jstat, jcmd ve jconsole'dur." (HTML line 1917)
- **Category:** technical error
- **Problem:** jconsole is a Swing GUI monitoring console that is started from the command line. It does not report information on the command line the way jps, jstat and jcmd do.
- **Evidence:** JDK tool documentation describes jconsole as "a graphical console that enables you to monitor and manage Java applications".
- **Reference:** JDK 21 Tool Specifications, "jconsole". Reference not fetched.
- **Correction:** "Komut satırında benzer bilgiyi veren araçlar jps, jstat ve jcmd'dir; JDK ile gelen jconsole ise aynı bilgileri basit bir grafik arayüzde gösterir."

### JAVA2-18. finalize() removal warning is emitted by default, not only with -Xlint   [verified] [low]
- **Location:** Bolum_06_Istisnalar_Ders_Notu.html › 6.11.4 final, finally ve finalize › "onu geçersiz kılan bir sınıf derlenirken -Xlint şu uyarıyı verir: finalize() in Object has been deprecated and marked for removal" (HTML line 2360)
- **Category:** misleading
- **Problem:** The `removal` lint category is on by default, so plain `javac` already prints this warning. The wording suggests that `-Xlint` is needed. The same note correctly says that `finally clause cannot complete normally` needs `-Xlint` (line 2592), which makes the contrast confusing.
- **Evidence:** `javac Fz.java` with no options, on a class overriding `finalize()`, printed: `Fz.java:2: warning: [removal] finalize() in Object has been deprecated and marked for removal`. The `[finally]` warning appeared only with `-Xlint`.
- **Reference:** JDK 21 javac documentation (`-Xlint` keys, `removal` enabled by default); JEP 421. Reference not fetched.
- **Correction:** "onu geçersiz kılan bir sınıf derlenirken javac, ek bir seçenek gerekmeden şu uyarıyı verir: …"

### JAVA2-19. Contradictory statements about PrintWriter having its own buffer   [verified] [low]
- **Location:** Bolum_08_Giris_Cikis_Islemleri_Ders_Notu.html › 8.4.6 › "yazici.close() önce kendi tamponunu, sonra BufferedWriter'ın tamponunu boşaltır" (HTML line 1034), compared with › 8.5.3 › "PrintWriter kendi başına tampon eklemez" (HTML line 1349) and Tablo 8.12 "Tampon: sardığı akışa bağlı" (HTML line 1198)
- **Category:** inconsistency
- **Problem:** `PrintWriter(Writer)` has no buffer of its own. It forwards every write to `out`, and `close()` simply calls `out.close()`. Lines 1349 and 1198 say this correctly. Line 1034 contradicts them by giving PrintWriter "its own buffer" in the PrintWriter→BufferedWriter→FileWriter chain.
- **Evidence:** In the Java SE 21 source, `PrintWriter.close()` → `out.close()`, and `PrintWriter.write(String,int,int)` → `out.write(...)`, with no internal char array. The note's own Table 8.14 trace relies on PrintWriter being unbuffered.
- **Reference:** Java SE 21 API, java.io.PrintWriter. Reference not fetched.
- **Correction:** "yazici.close() BufferedWriter'ın tamponunu boşaltır, en sonunda FileWriter'ı ve dosyayı kapatır."

### JAVA2-20. Read count for block copy omits the final EOF read   [verified] [low]
- **Location:** Bolum_08_Giris_Cikis_Islemleri_Ders_Notu.html › 8.7.4 Kod izleme: blok kopyalama › "Okuma ve yazma sayısı dosya boyunun dizi boyuna bölümünün tavanıdır: ⌈39/16⌉ = 3." (HTML line 1785)
- **Category:** inconsistency
- **Problem:** Tablo 8.16, just above, shows four `read` calls (16, 16, 7, −1). Elsewhere the note counts the end-of-file read as a read (lines 1430, 1695, 2921). Only the writes number ⌈39/16⌉ = 3.
- **Evidence:** Tablo 8.16 steps 3, 6, 9 and 12 are four executions of the `while ((boyut = in.read(parca)) > -1)` line.
- **Reference:** The note itself (Tablo 8.16; lines 1695, 2921).
- **Correction:** "Yazma sayısı dosya boyunun dizi boyuna bölümünün tavanıdır: ⌈39/16⌉ = 3; okuma sayısı, dosya sonunu bildiren son okumayla birlikte bir fazladır: 4."

### JAVA2-21. Head First Java 3rd edition cited without its third author   [verified] [low]
- **Location:** Bolum_08_Giris_Cikis_Islemleri_Ders_Notu.html › 8.17 Kaynaklar › "K. Sierra ve B. Bates, Head First Java, 3. baskı, O'Reilly, 2022" (HTML line 2944)
- **Category:** reference
- **Problem:** The 3rd edition (2022) is by Kathy Sierra, Bert Bates and Trisha Gee. Chapter 6 of the same course (line 2649) cites it correctly with all three authors.
- **Evidence:** O'Reilly catalogue entry for Head First Java, 3rd Edition (ISBN 9781491910771). Compare Bölüm 6 line 2649.
- **Reference:** Sierra, Bates, Gee, Head First Java, 3rd ed., O'Reilly, 2022.
- **Correction:** "K. Sierra, B. Bates ve T. Gee, Head First Java, 3. baskı, O'Reilly, 2022 (Bölüm 16: Saving Objects (and Text))."

### JAVA2-22. "Every Java thread maps to an OS thread" contradicts the JDK 21 virtual threads introduced later in the same note.   [verified] [low]
- **Location:** Bolum_10 › 10.1.5 JVM ve iş parçacıkları › "Günümüzün JVM'lerinde her Java iş parçacığı bir işletim sistemi iş parçacığına karşılık gelir; çizelgelemeyi işletim sistemi yapar." (HTML line 346), against 10.11.6, "Sanal iş parçacıklarını işletim sistemi değil JVM yönetir; milyonlarcası açılabilir." (HTML line 2740)
- **Category:** inconsistency / outdated
- **Problem:** The note targets JDK 21, where virtual threads are final (JEP 444). Virtual threads are `java.lang.Thread` instances that are not 1:1 with OS threads. The JVM mounts them M:N on carrier platform threads. As written, the unqualified statement at line 346 is false for JDK 21 and contradicts line 2740.
- **Evidence:** JEP 444: "A virtual thread is an instance of java.lang.Thread that is not tied to a particular OS thread. A platform thread … is implemented as a thin wrapper around an OS thread."
- **Reference:** JEP 444, Virtual Threads (JDK 21), https://openjdk.org/jeps/444. Java SE 21 API, `java.lang.Thread` ("Platform threads" / "Virtual threads"). Reference (not fetched).
- **Correction:** "Günümüzün JVM'lerinde her platform iş parçacığı (new Thread ile oluşturulan klasik iş parçacığı) bir işletim sistemi iş parçacığına karşılık gelir ve çizelgelemeyi işletim sistemi yapar. Java 21'deki sanal iş parçacıkları ise JVM tarafından az sayıdaki platform iş parçacığı üzerinde çalıştırılır (bkz. 10.11.6)."

### JAVA2-23. ACID isolation is stated as an absolute guarantee. It depends on the transaction isolation level, which the note never mentions.   [verified] [low]
- **Location:** Bolum_11 › 11.9.1 İşlem ve ACID › "Yalıtım (isolation): eş zamanlı işlemler birbirinin yarım hâlini görmez. Havale sürerken başka bir program Ece'nin bakiyesini okursa ya havaleden önceki ya da sonraki değeri görür, aradaki değeri görmez." (HTML line 1857)
- **Category:** misleading
- **Problem:** Which anomalies are excluded depends on the isolation level, which JDBC exposes through `Connection.setTransactionIsolation`. Under `TRANSACTION_READ_UNCOMMITTED`, dirty reads are allowed and the reader *can* see the uncommitted 800 (the "aradaki değer"). MySQL/InnoDB supports this level. In SQLite it is available with shared cache plus `PRAGMA read_uncommitted`. Even under READ COMMITTED, the default in PostgreSQL and Oracle, a reader that reads Ali's and Ece's balances in two statements can see a total that never existed at any single moment (non-repeatable read or read skew). The demonstration at lines 1861–1867 is correct only for SQLite's default, which is serializable.
- **Evidence:** The JDBC `Connection` constants `TRANSACTION_READ_UNCOMMITTED`, `TRANSACTION_READ_COMMITTED`, `TRANSACTION_REPEATABLE_READ` and `TRANSACTION_SERIALIZABLE`, and their javadoc on dirty, non-repeatable and phantom reads.
- **Reference:** Java SE 21 API, `java.sql.Connection#setTransactionIsolation`. ANSI SQL-92 §4.28. Oracle JDBC tutorial "Using Transactions" (section on isolation levels). Reference (not fetched).
- **Correction:** Add after the sentence: "Bu güvencenin ne kadar güçlü olduğu yalıtım düzeyine bağlıdır (conn.setTransactionIsolation). SQLite varsayılan olarak en güçlü düzeyde (SERIALIZABLE) çalışır; READ_UNCOMMITTED düzeyinde ise commit edilmemiş değer görülebilir."

### JAVA2-24. "The connection is always obtained with DriverManager.getConnection" overstates the case. The JDK documentation names DataSource as the preferred way.   [verified] [low]
- **Location:** Bolum_11 › 11.5.1 JDBC nedir? › "Bağlantı her zaman DriverManager.getConnection ile alınır; hangi sınıfın nesnesinin döneceğine sürücü karar verir." (HTML line 1025). Also "programcı yalnız DriverManager'ı doğrudan çağırır" (line 1046).
- **Category:** outdated
- **Problem:** DriverManager is fine for the chapter's small programs. But "her zaman" teaches that it is the only legitimate way. The java.sql documentation states that a `DataSource` is the preferred means of obtaining connections, and real applications, including the connection pools and the JPA/Hibernate the note mentions at line 1752, use `javax.sql.DataSource`. The note's own argument, avoiding dependence on a concrete driver class, is the argument *for* DataSource.
- **Evidence:** Java SE 21 `java.sql.DriverManager` class javadoc: "NOTE: The DataSource interface, provides another way to connect to a data source. The use of a DataSource object is the preferred means of connecting to a data source."
- **Reference:** Java SE 21 API, `java.sql.DriverManager` and `javax.sql.DataSource`. Reference (not fetched).
- **Correction:** "Bu bölümün programlarında bağlantı DriverManager.getConnection ile alınır; hangi sınıfın nesnesinin döneceğine sürücü karar verir. Büyük uygulamalarda ise bağlantılar çoğunlukla bir bağlantı havuzunun sunduğu javax.sql.DataSource nesnesinden alınır; JDK belgeleri de bu yolu önerir."

### JAVA2-25. The interrupt trace table's output and code text do not match the program.   [verified] [low]
- **Location:** Bolum_10 › 10.11.3 Kesme › Tablo 10.20, step 7: "8: System.out.println("iptal edildi!") … Yeni çıktı: iptal edildi!" (HTML line 2575). Step 6: "isci.interrupt();   // isci sleep() içinde" (line 2574).
- **Category:** inconsistency
- **Problem:** The program prints `İş parçacığı iptal edildi!` (code line 2546, output line 2560). Its comment reads `// sleep() içindeyken kes` (line 2551). The trace table shows a different statement and a different output line. A reader comparing the table with the run gets a mismatch.
- **Evidence:** Compare lines 2546/2560 with line 2575, and line 2551 with line 2574.
- **Reference:** n/a (internal consistency).
- **Correction:** In Table 10.20, step 7, use `8: System.out.println("İş parçacığı iptal edildi!");` with output `İş parçacığı iptal edildi!`. In step 6, use the code's own comment, `// sleep() içindeyken kes`.

### JAVA2-26. "An unfilled placeholder counts as NULL" is presented as general JDBC behaviour. It is a SQLite-driver quirk.   [suspected] [low]
- **Location:** Bolum_11 › 11.7.3 Yer tutucular › "Doldurulmayan bir yer tutucu NULL sayılır. Üç yer tutuculu ekleme yalnız iki değer verilerek çalıştırıldığında NOT NULL constraint failed: kisiler.yas iletisi alındı." (HTML line 1550)
- **Category:** misleading
- **Problem:** Elsewhere the note carefully separates driver-specific behaviour from the standard (lines 1283, 1353, 1554, 2015). Here, xerial sqlite-jdbc behaviour is stated as a general rule. Mainstream drivers reject execution when a parameter is unset. PostgreSQL pgJDBC throws `SQLException: No value specified for parameter 3.` MySQL Connector/J throws `SQLException: No value specified for parameter 3`. Students who rely on "unset = NULL" will see different behaviour on the MySQL server the chapter introduces in 11.8.4.
- **Evidence:** Known behaviour of pgJDBC (`SimpleParameterList.checkAllParametersSet`) and MySQL Connector/J (`ClientPreparedQueryBindings.checkAllParametersSet`). The SQLite behaviour comes from SQLite's C API, where unbound parameters are NULL.
- **Reference:** sqlite.org "Binding Values To Prepared Statements" ("Unbound parameters are interpreted as NULL"); pgJDBC and Connector/J source. Reference (not fetched).
- **Correction:** "SQLite sürücüsünde doldurulmayan bir yer tutucu NULL sayılır (SQLite'ın C arayüzünün kuralı); üç yer tutuculu ekleme yalnız iki değerle çalıştırıldığında NOT NULL constraint failed: kisiler.yas alındı. PostgreSQL ve MySQL sürücüleri ise bu durumda 'No value specified for parameter 3' iletisiyle SQLException fırlatır. Her yer tutucu açıkça doldurulmalıdır; NULL isteniyorsa setNull kullanılır."

### JAVA2-27. Object size is stated as "the sum of its fields"   [suspected (clearly reasoned)] [low]
- **Location:** Bolum_04_01 › 4.1.3.4 › "Bir nesnenin bellekte kapladığı yer, alanlarının toplamı kadardır … bin Araba nesnesi oluşturmak bin kez iki referanslık yer tutar" (HTML line 664)
- **Category:** misleading
- **Problem:** Every object also carries a header (mark word + class pointer: 12 bytes on 64-bit HotSpot with compressed class pointers, 16 without) and is padded to an 8-byte boundary. For this two-reference `Araba`, the header is larger than the fields (≈ 12 + 2×4 = 20 → 24 bytes with compressed oops), so "bin kez iki referanslık yer" understates the memory by about a factor of three. The point being taught (methods are not copied per object) is correct; only the size statement is wrong.
- **Evidence:** HotSpot object layout (can be checked with JOL: `ClassLayout.parseClass(Araba.class).toPrintable()` → instance size 24 bytes, of which 8 are fields).
- **Reference:** OpenJDK HotSpot object header layout; JOL (Java Object Layout) tool; JEP 450 (Compact Object Headers, experimental) for the header-size discussion.
- **Correction:** "Bir nesnenin bellekte kapladığı yer, alanlarının toplamına ek olarak JVM'in her nesneye eklediği küçük bir başlıktan (64 bit JVM'lerde tipik olarak 12–16 bayt) oluşur. Metotlar her nesnede kopyalanmaz; sınıfın kodu bellekte bir kez bulunur. Bu yüzden bin Araba nesnesi bin başlık ve bin kez iki referanslık yer tutar, ama bilgiYazdir'ın kodu yalnızca bir kez yer kaplar."

### JAVA2-28. JUnit version information is stale (JUnit 6 is the current major version)   [suspected] [low]
- **Location:** Bolum_07_Test_ve_Hata_Ayiklama_Ders_Notu.html › 7.3.2 JUnit çerçevesi › Tablo 7.3 and `testImplementation("org.junit.jupiter:junit-jupiter:5.11.4")` (HTML lines 410–422). Also › 7.13/7.14 "junit.org/junit5/docs/current/user-guide" (HTML lines 2223, 2232).
- **Category:** outdated
- **Problem:** JUnit 6.0 (GA September 2025; Java 17 baseline, unified versioning of Platform/Jupiter/Vintage) has replaced JUnit 5 as the current line. Tablo 7.3 ends at JUnit 5 and the dependency pins 5.11.4 (December 2024). The "current" user-guide URL on junit.org now serves JUnit 6 documentation. Choosing JUnit 5 for the course is legitimate, and the Jupiter API used here is unchanged in 6. But the note should not present 5.x as the latest version.
- **Evidence:** Release history of JUnit (6.0.0 released 2025-09-30). From knowledge; not fetched.
- **Reference:** JUnit release notes, https://docs.junit.org/ (not fetched).
- **Correction:** Add a row to Tablo 7.3, "JUnit 6 (2025): aynı Jupiter API'si, Java 17+; sürüm numaraları birleşti". Then add a sentence: "Bu nottaki testler JUnit 6 ile de değişmeden çalışır." Either update the coordinate to a current release or say explicitly that 5.11.4 is the version the note was tested with. Point the user-guide links at docs.junit.org.

### JAVA2-29. Selector/"one thread per connection" comparison ignores JDK 21 virtual threads   [suspected] [low]
- **Location:** Bolum_08_Giris_Cikis_Islemleri_Ders_Notu.html › 8.10.2 Akış mı, kanal mı? › Tablo 8.21 "Çok bağlantı: bağlantı başına bir iş parçacığı / tek iş parçacığı ve seçici" and "Bin istemcili bir sunucu bin iş parçacığı açmak zorunda kalır." (HTML lines 2273, 2279). Also › 8.10.9 "Kanallar … çok sayıda ağ bağlantısı için öne çıkar." (HTML line 2681)
- **Category:** outdated / misleading
- **Problem:** The note targets JDK 21, where virtual threads are final (JEP 444). With virtual threads, one blocking thread per connection on classic `java.io`/`Socket` code scales to many thousands of connections. Presenting NIO selectors as the only way to scale was standard before Java 21 but is now incomplete. JEP 444 explicitly recommends the thread-per-request style again.
- **Evidence:** JEP 444 (Virtual Threads, final in JDK 21) motivates itself with exactly this server scenario.
- **Reference:** https://openjdk.org/jeps/444. Reference not fetched.
- **Correction:** Append to the paragraph at line 2279: "Java 21'den beri sanal iş parçacıkları (virtual threads, Executors.newVirtualThreadPerTaskExecutor()) bağlantı başına bir iş parçacığı düzenini binlerce bağlantı için de ucuz hâle getirir; seçici bugün daha çok çerçevelerin (Netty vb.) iç yapısında kullanılır."

### JAVA2-30. The cache-staleness explanation of visibility presents a hardware myth as the mechanism.   [suspected] [low]
- **Location:** Bolum_10 › 10.5.4 Bayrakla durdurmak › "İşçi bayrağı ilk okuduğu değerle önbellekte ya da bir yazmaçta tutabilir ve değişikliği hiç görmeyebilirdi." (HTML line 1034). Also 10.7.1, "İşlemciler hız için değerleri çekirdeğe yakın önbelleklerde ya da yazmaçlarda tutar … başka bir çekirdekteki iş parçacığı ana belleğe yeni değeri yazsa bile ilk iş parçacığı eski değerle çalışmayı sürdürür" (line 1370), and Şekil 10.15, "Çekirdek 1: main önbellek: dur = true … Ana bellek" (lines 1378–1379).
- **Category:** misleading
- **Problem:** On the CPUs Java runs on, cores' data caches are kept coherent by hardware (MESI-family protocols). A value in a cache cannot stay stale indefinitely. The note itself gives the real cause of the observed hang at line 1415: the JIT hoists the non-volatile read out of the loop, keeping it in a register. Store buffers and compiler or CPU reordering explain the remaining effects. Line 1370 is hedged as a "sezgisel model", but line 1034 is not, and Fig. 10.15 draws the stale value in a cache labelled as real hardware. Students come away believing that `volatile` means "bypass the CPU cache". That is a widespread misconception, and JLS ch. 17 does not describe volatile that way.
- **Evidence:** The note's own correct explanation at line 1415. Cache coherence is standard, for example Hennessy & Patterson, *Computer Architecture: A Quantitative Approach*, 6th ed., §5.2. JLS §17.4 defines visibility only through happens-before.
- **Reference:** JLS SE 21 §17.4–17.4.5. Hennessy & Patterson 6th ed. §5.2. Reference (not fetched).
- **Correction:** At line 1034: "…İşçi bayrağı bir kez okuyup bir yazmaçta tutabilir (JIT bu okumayı döngünün dışına taşıyabilir) ve değişikliği hiç görmeyebilirdi." In Fig. 10.15 and line 1370, drop "önbellek" as the place where the stale value lives, or say explicitly that the cache picture is only a metaphor and that the actual causes are register caching or JIT hoisting and reordering.

### JAVA2-31. The 77% / 23% "usage share" of relational vs NoSQL databases is unsourced and probably mislabelled.   [suspected] [low]
- **Location:** Bolum_11 › 11.1.5 Veri tabanı türleri › "Kullanımın büyük bölümü, yaklaşık yüzde 77'si, bu gruptadır." / "Kullanım payı yaklaşık yüzde 23'tür (Şekil 11.5)." (HTML lines 336, 338, Şekil 11.5 at 341–342)
- **Category:** reference
- **Problem:** No source or date is given, and such shares are not a measure of "kullanım" (usage). The figures look like DB-Engines' "popularity score by database model". That metric is built from web mentions, job offers and similar signals, not from deployments, and it changes year to year. Recent values for relational systems are in the low 70s. Presented as a fixed usage share, it is a misleading statistic.
- **Evidence:** Reasoned. DB-Engines' "Ranking per database model category" is the usual origin of such pie charts and is explicitly a popularity metric. The exact current value was not fetched.
- **Reference:** DB-Engines, "DBMS popularity broken down by database model", https://db-engines.com/en/ranking_categories. Reference (not fetched).
- **Correction:** Either drop the percentages ("Kullanımın büyük bölümü bu gruptadır"), or cite them: "DB-Engines popülerlik puanına göre (ay/yıl) yaklaşık %…; bu puan kurulum sayısı değil, web'deki anılma, iş ilanı gibi göstergelerden hesaplanır." Update Şekil 11.5's caption to match.

Total: 31 (verified 25, suspected 6)

# Bilgisayar ve Programlamaya Giriş

## COMP1

Scope: Bolum_01_01 … Bolum_04_03 (*_Ders_Notu.html). Worked numbers were recomputed in Python. The Java programs in 4.2 and 4.3 were compiled and run with JDK 21.0.3. 

### COMP1-1. Start menu described with the pre-2025 layout ("Tüm uygulamalar" button), which current Windows 11 no longer has   [verified] [medium]
- **Location:** Bolum_02_02_Windows_Isletim_Sistemi_Ders_Notu › 2.2.1.3 Başlat menüsü ve arama › "Sağ üstteki Tüm uygulamalar bağlantısı yüklü bütün uygulamaların alfabetik listesini açar." (HTML line 216); Şekil 2.2.2 sketch "Sabitlenenler … Tüm uygul. ›" and caption "(2) sabitlenen uygulamalar ve Tüm uygulamalar bağlantısı" (HTML lines 223–224)
- **Category:** outdated
- **Problem:** The note says it follows current Windows 11 (HTML line 177). Starting with the 24H2/25H2 cumulative update KB5067036 (optional preview at the end of October 2025, general rollout with the November 2025 Patch Tuesday), Windows 11 uses a redesigned Start menu. It is one scrollable page with Sabitlenenler, Önerilenler and an "All / Tümü" section on the main page, and that section has Category, Grid and List views. The separate "All apps / Tüm uygulamalar ›" button, and the extra page it opened, are gone. As of December 2026, a student on an updated Windows 11 PC will not find the button that the text and Figure 2.2.2 describe.
- **Evidence:** Microsoft release notes for KB5067036 and press coverage of the rollout (Windows Central, BleepingComputer, Neowin, October–November 2025). Microsoft Q&A threads from users asking where the "All apps" button went on 25H2.
- **Reference:** Microsoft Support, "October 28, 2025—KB5067036 (OS Builds 26200.7019 and 26100.7019) Preview" (not fetched). https://www.bleepingcomputer.com/news/microsoft/how-to-use-the-new-windows-11-start-menu-now-rolling-out/
- **Correction:** Replace the sentence with: "Sabitlenenler ve Önerilenler'in altında, menü aşağı kaydırılınca yüklü bütün uygulamaları gösteren Tümü bölümü gelir; bu bölüm kategori, ızgara ya da liste görünümünde gösterilebilir. (Eski Windows 11 sürümlerinde bu liste sağ üstteki Tüm uygulamalar düğmesiyle açılırdı.)" In Figure 2.2.2, replace "Tüm uygul. ›" with a "Tümü" section below Önerilenler.

### COMP1-2. Python output block has no source program, and "52.33" does not follow from anything in the note   [verified] [medium]
- **Location:** Bolum_04_03_Programlamaya_Giris_Ders_Notu.html › 4.3.6.2 İşleç önceliği › "Python'da aynı ifadeler bir fark dışında aynı sonuçları verir:" (HTML lines 1430–1438)
- **Category:** inconsistency
- **Problem:** The paragraph says Python gives the same results for "the same expressions", and then shows only an output block (`185.0 / 81.67 / 52.33 / 14 20 10.0 3 2 / 10`). The Python code that produces this output is not shown anywhere in the note. The output also does not match "the same expressions": the Java `Oncelik` program just above prints seven values (14, 20, 10, 3, 2, 2, 9). The Python block has three extra average lines and is missing `20/(4*2)` and `10-(4-3)`. The line `52.33` cannot be derived from any data in this note. It comes from the study-question deck (40 + 55 + 62 = 157, 157 / 3 ≈ 52.33 in `sunumlar/Bolum_04_03_..._Calisma_Sorulari.html`, line 320). A student cannot reproduce or check this block. The note's own claim that "Java ve Python örneklerinin çıktıları gerçek çalıştırmalardan alınmıştır" cannot be verified for this block.
- **Evidence:** The HTML lines 1428–1440 contain only a `<pre>` with the output and no code block before it. `grep 52.33` over files/computer finds only this block, the English translation, and the study-question decks.
- **Reference:** The note itself, Tablo 4.3.13 and the `Oncelik` program.
- **Correction:** Insert the Python program before the output. One version consistent with the shown output is:
  `n1, n2, n3 = 70, 85, 90` / `print(n1 + n2 + n3 / 3)` / `print(round((n1 + n2 + n3) / 3, 2))` / `print(round((40 + 55 + 62) / 3, 2))` / `print(2 + 3 * 4, (2 + 3) * 4, 20 / 4 * 2, 10 - 4 - 3, 7 % 3 + 1)` / `print(20 // 4 * 2)`.
  Then change the lead sentence to something like "Aynı hesapların Python karşılığı ve çıktısı:". Alternatively, drop the `52.33` line and use only data from the note (the 185.0 and 81.67 lines plus the five table expressions).

### COMP1-3. TCP state trace mixes two conventions; client state in row 2 is wrong   [verified] [low]
- **Location:** Bolum_01_04_Internet_Ders_Notu.html › 1.4.4.1 TCP: üçlü el sıkışma, veri ve kapanış › Tablo 1.4.14, row 2 "SYN + ACK | 5000 | 1001 | SYN-SENT | SYN-RECEIVED" (HTML line 997)
- **Category:** inconsistency
- **Problem:** The state columns follow "state after the segment is received" in rows 1 and 8: in row 1 the server is already SYN-RECEIVED, and in row 8 the client is already TIME-WAIT before it sends the final ACK in row 9. Under that convention the client must be ESTABLISHED after it receives the SYN+ACK in row 2. RFC 9293 moves the client from SYN-SENT to ESTABLISHED when it receives a valid SYN,ACK and sends its ACK. The table still shows SYN-SENT, so it contradicts its own convention. Row 7 (client after receiving the ACK of its FIN) is FIN-WAIT-2 in RFC terms; "FIN-WAIT" is an acceptable simplification.
- **Evidence:** RFC 9293 §3.3.2 state diagram: SYN-SENT --rcv SYN,ACK / snd ACK--> ESTABLISHED; FIN-WAIT-1 --rcv ACK of FIN--> FIN-WAIT-2; FIN-WAIT-2 --rcv FIN / snd ACK--> TIME-WAIT.
- **Reference:** RFC 9293, Transmission Control Protocol, 2022, §3.3.2 (reference, not fetched).
- **Correction:** Row 2, client state: "ESTABLISHED". Optionally change row 7 and row 6 to "FIN-WAIT-2" and "FIN-WAIT-1", or add a caption line saying "Durum sütunları, bölüt karşı tarafa ulaştıktan sonraki durumu gösterir."

### COMP1-4. Assembly example claims to be RISC-style but uses a memory operand in ADD   [verified] [low]
- **Location:** Bolum_01_03_Bilgisayarlar_Ders_Notu.html › 1.3.9.2 Kod izleme: total = a + b › "ADD R1, b ; R1 ← R1 + b" and "Bu yükle–hesapla–yaz örüntüsü, RISC tarzı işlemcilerde…" (HTML lines 1561, 1582)
- **Category:** inconsistency
- **Problem:** `ADD R1, b` adds a value read directly from memory, and Tablo 1.3.21 says "b okunur, ALU 12 + 8 = 20 hesaplar". The same paragraph says "ALU yalnız yazmaçlarla çalışır" and calls the pattern RISC-style. In 1.3.8.4 (Tablo 1.3.19 and the text after it) the note defines RISC as "Belleğe yalnız LOAD ve STORE erişir". A register–memory ADD is the CISC trait the note contrasts with RISC. The SUB variant ("SUB R1, b") has the same problem.
- **Evidence:** Compare with the note's own RISC listing in 1.3.8.4: `LOAD R1,a / LOAD R2,b / ADD R1,R1,R2 / STORE R1,a`.
- **Reference:** Patterson & Hennessy, Computer Organization and Design RISC-V Edition, Ch. 2 (load–store architecture) (reference, not fetched).
- **Correction:** Use `LOAD R1, a` / `LOAD R2, b` / `ADD R1, R1, R2` / `STORE R1, total`, with one more row in Tablo 1.3.21 and "dört makine komutuna" in the text. Alternatively, keep the code and drop the words "RISC tarzı" and "ALU yalnız yazmaçlarla çalışır".

### COMP1-5. "Transport header contains sequence number" is attributed to UDP as well   [verified] [low]
- **Location:** Bolum_01_04_Internet_Ders_Notu.html › 1.4.2.2 Protokoller katman katman çalışır › Tablo 1.4.7 row "Taşıma | TCP, UDP | Kaynak ve hedef port, sıra numarası" (HTML line 509)
- **Category:** misleading
- **Problem:** The UDP header has only four fields: source port, destination port, length and checksum. It has no sequence number. The row lists TCP and UDP together and then gives "sıra numarası" as a header field, so it implies UDP carries one. That contradicts 1.4.2.1, which says UDP does no ordering or recovery.
- **Evidence:** RFC 768 header format: Source Port, Destination Port, Length, Checksum.
- **Reference:** RFC 768, User Datagram Protocol, 1980 (reference, not fetched).
- **Correction:** "Kaynak ve hedef port; TCP'de ayrıca sıra ve onay numarası".

### COMP1-6. USB speed table omits current maxima; inconsistent with the note's own later table   [verified] [low]
- **Location:** Bolum_01_02_Bilgisayar_Donanimi_Ders_Notu.html › 1.2.5.3 USB ve diğer portlar › Tablo 1.2.8 "USB sürümleri ve en yüksek teorik hızları": "USB4 | 20 veya 40 Gbit/s", "Thunderbolt 4 | 40 Gbit/s" (HTML lines 772–779)
- **Category:** outdated
- **Problem:** The table is titled "en yüksek teorik hızlar", but its top values are 40 Gbit/s. USB4 Version 2.0 (USB-IF, October 2022) defines 80 Gbit/s, and up to 120 Gbit/s in one direction in asymmetric mode. Thunderbolt 5 (announced 2023, shipping since 2024) offers 80 Gbit/s with a 120 Gbit/s boost. Tablo 1.2.19 in the same note already says "USB4 Sürüm 2.0 daha da yüksek hız tanımlar", so the two tables disagree. The pitfall box ("öbürü USB4 (40 Gbit/s) olabilir") is fine.
- **Evidence:** USB-IF USB4 Specification Version 2.0 (2022); Intel Thunderbolt 5 announcement (Sept 2023).
- **Reference:** USB-IF, USB4 Specification v2.0; Intel Thunderbolt 5 technology brief (reference, not fetched).
- **Correction:** Change the row to "USB4 | 20 / 40 Gbit/s (USB4 2.0: 80 Gbit/s)" and either change Thunderbolt to "Thunderbolt 4 / 5 | 40 / 80 Gbit/s" or add a footnote.

### COMP1-7. Unicode size overstated as "hundreds of thousands" of characters   [verified] [low]
- **Location:** Bolum_01_03_Bilgisayarlar_Ders_Notu.html › 1.3.4.3 Unicode ve kod noktası › "…emojiyi kapsayan yüz binlerce karakter içerir." (HTML line 816)
- **Category:** technical error
- **Problem:** Unicode 16.0 (2024) encodes 154,998 characters and Unicode 17.0 (September 2025) encodes 159,801. "Yüz binlerce" (hundreds of thousands) overstates this. The code space has 1,114,112 code points, but most are unassigned.
- **Evidence:** Unicode 17.0.0 release summary: 159,801 total characters.
- **Reference:** The Unicode Consortium, Unicode 17.0.0, https://www.unicode.org/versions/Unicode17.0.0/ (reference, not fetched).
- **Correction:** "…emojiyi kapsayan yaklaşık 160.000 karakter içerir (kod alanı 1.114.112 kod noktasıdır)."

### COMP1-8. "Windows 10 after 14 Oct 2025 gets no more security updates" leaves out ESU and LTSC   [verified] [low]
- **Location:** Bolum_02_02_Windows_Isletim_Sistemi_Ders_Notu › 2.2.1.1 Windows ve sürümleri › "Desteği biten bir sürüm çalışmaya devam eder, ama artık güvenlik güncellemesi almaz." (HTML line 177). Also Bolum_02_01_Yazilim_ve_Isletim_Sistemleri_Ders_Notu › 2.1.11 Güncelleme ve destek › "Windows 10 yüklü bir bilgisayar 14 Ekim 2025'ten sonra da açılır, ama o tarihten sonra bulunan güvenlik açıkları kapatılmaz." (HTML line 1573)
- **Category:** misleading
- **Problem:** The date is correct: mainstream Windows 10 22H2 Home/Pro support ended on 14 October 2025. But Microsoft kept shipping monthly security updates after that date through the Extended Security Updates (ESU) program. For consumers, ESU ran until 13 October 2026 and could be had free with Windows Backup sync or Microsoft Rewards points, or for USD 30. For organizations, ESU is paid and lasts up to three years, until October 2028. Windows 10 LTSC editions also have later end dates (Enterprise LTSC 2021: January 2027; IoT Enterprise LTSC 2021: January 2032). Stated without qualification, "no security updates after 14 Oct 2025" is wrong for ESU-enrolled and LTSC machines. The 2.1 note's claim that holes found after that date are not patched is wrong for the same machines.
- **Evidence:** Microsoft's Windows 10 end-of-support and ESU announcements.
- **Reference:** https://www.microsoft.com/windows/end-of-support ; Microsoft Learn, "Extended Security Updates (ESU) program for Windows 10" (not fetched)
- **Correction:** Add one sentence after the date in both notes: "Ücretli ya da kayıtla alınan Genişletilmiş Güvenlik Güncelleştirmeleri (ESU) programındaki bilgisayarlar bireysel kullanıcılarda 13 Ekim 2026'ya, kurumlarda en çok üç yıl daha güvenlik güncellemesi almaya devam eder; bunun dışında kalan Windows 10 bilgisayarlar güncelleme almaz."

### COMP1-9. "An SSD read lasts tens of thousands of CPU instructions" contradicts the note's own 0.1 ms figure   [verified] [low]
- **Location:** Bolum_02_01_Yazilim_ve_Isletim_Sistemleri_Ders_Notu › 2.1.3.2 Sistem çağrısı adım adım › "Disk, işlemciye göre çok yavaştır; bir SSD okuması on binlerce işlemci komutu kadar sürer." (HTML line 485)
- **Category:** inconsistency
- **Problem:** Section 2.1.5.3 of the same note (HTML lines 927–931) gives an SSD read as about 0.1 ms. At a typical 3 GHz clock, 0.1 ms is 3 × 10⁵ cycles. With a modern core retiring more than one instruction per cycle, that is several hundred thousand to about a million instructions, not "tens of thousands". The statement understates the gap by about an order of magnitude and disagrees with the note's own number.
- **Evidence:** 0.1 ms × 3 × 10⁹ cycles/s = 300,000 cycles. Even at an IPC of 1, that is 3 × 10⁵ instructions.
- **Reference:** Arpaci-Dusseau, OSTEP, Ch. 37 "Hard Disk Drives" / Ch. 44 "Flash-based SSDs" (latency figures); the note's own 2.1.5.3.
- **Correction:** "…bir SSD okuması (yaklaşık 0,1 ms) yüz binlerce işlemci komutu kadar sürer."

### COMP1-10. Precedence table and summary leave out Excel's reference operators, which rank above negation   [verified] [low]
- **Location:** Bolum_03_02_Microsoft_Excel_Ders_Notu.html › 3.2.4.2 İşleç önceliği › Tablo 3.2.3 "1 Parantez · 2 Olumsuzlama · 3 Yüzde …" (HTML lines 520–530). Also 3.2.14 Özet "İşleç önceliği: parantez, olumsuzlama, yüzde, …" (line 1734) and Tablo 3.2.17 (line 1752).
- **Category:** misleading / inconsistency
- **Problem:** Section 3.2.4.1 (line 504) introduces the reference operator `:` as one of Excel's operators. The precedence table and the summary then rank negation 2nd, directly after parentheses, and do not mention `:` at all. In Microsoft's precedence table, the reference operators `:` (range), single space (intersection) and `,` (union) come first, before negation. So "olumsuzlama ikinci sıradadır" (line 579) is inaccurate. The table is also inconsistent with the operator list given a few lines earlier.
- **Evidence:** Microsoft's order is: reference operators (: space ,) → – (negation) → % → ^ → * / → + – → & → comparison. The note's order matches this except that the reference operators are missing.
- **Reference:** Microsoft Support, "Calculation operators and precedence in Excel" (reference not fetched).
- **Correction:** Add a row "Başvuru işleçleri (`:`, boşluk) | =TOPLA(A1:A3)" above Olumsuzlama and renumber the rows. Alternatively, add one sentence saying that the range operator `:` is evaluated before all arithmetic operators. Adjust line 579 and the summary to match.

### COMP1-11. Lower-casing claim is wrong for Java, the course language   [verified] [low]
- **Location:** Bolum_04_01_Algoritmalar_Ders_Notu.html › 4.1.3.4 Palindrom › Sık yapılan hata › "Birçok programlama dilinin küçük harfe çevirme işlemi, dil ayarı belirtilmezse İngilizce kuralını uygular ve “I” harfini “i” yapar." (HTML line 589)
- **Category:** misleading
- **Problem:** The note says that when no locale is given, lower-casing falls back to the English rule. Java's `String.toLowerCase()` with no argument does not do this. It uses `Locale.getDefault()`, so on a machine set to Turkish, "Irmak".toLowerCase() already returns "ırmak". The classic Java "Turkish I" bug is the reverse case: code that expects locale-independent results (for example, keywords or file extensions) breaks on Turkish systems. Python's `str.lower()` and JavaScript's `toLowerCase()` do apply the locale-independent Unicode mapping (I → i), so the statement holds for them but not for Java. The course uses Java (4.1.6 says "Arama algoritmaları Java ile yazılmıştır").
- **Evidence:** JDK 21: `java -Duser.language=tr -Duser.country=TR L` prints `tr_TR true` for `"Irmak".toLowerCase().equals("ırmak")`. With `-Duser.language=en` it prints `false`. Python `'Irmak'.lower()` gives `irmak`.
- **Reference:** Oracle, Java SE 21 API, `String.toLowerCase()`: "equivalent to calling toLowerCase(Locale.getDefault())" (reference, not fetched).
- **Correction:** "Küçük harfe çevirme işleminin sonucu dile bağlıdır. Python ve JavaScript, dil belirtilmezse “I” harfini her zaman “i” yapar. Java'nın toLowerCase() metodu ise bilgisayarın dil ayarını kullanır, bu yüzden aynı program farklı bilgisayarlarda farklı sonuç verebilir. Türkçede “I”nın küçüğü “ı”, “İ”nin küçüğü “i”dir; dil açıkça belirtilmelidir, örneğin toLowerCase(Locale.forLanguageTag("tr"))."

### COMP1-12. Television frame rate given as "mostly 30 fps", which does not hold in Turkey or Europe   [verified] [low]
- **Location:** Bolum_01_01_Temel_Kavramlar_Ders_Notu.html › 1.1.3.4 Ses ve video › "Sinema geleneksel olarak 24 fps, televizyon ve internet videoları çoğunlukla 30 fps kullanır" (HTML line 774)
- **Category:** misleading
- **Problem:** 30 fps (29.97) is the NTSC/ATSC rate used in the Americas and Japan. Television in Turkey and Europe, and in most of the rest of the world (PAL/SECAM, DVB, 50 Hz regions), uses 25 fps (50i/50p). For this course's readers, "TV mostly 30 fps" is wrong.
- **Evidence:** ITU-R BT.601 and BT.709 define both the 525/59.94 and 625/50 families. EBU and DVB broadcasts in Turkey and Europe use 25 frames per second.
- **Reference:** ITU-R Recommendation BT.709-6; EBU Tech 3299 (reference, not fetched).
- **Correction:** "Sinema geleneksel olarak 24 fps kullanır; televizyon Türkiye ve Avrupa'da 25 fps, Amerika'da 30 fps'tir; internet videolarında 30 fps yaygındır."

### COMP1-13. HDD "typical capacity 1–20 TB" is dated   [suspected] [low]
- **Location:** Bolum_01_02_Bilgisayar_Donanimi_Ders_Notu.html › 1.2.4.1 Bellek hiyerarşisi › Şekil 1.2.9 and Tablo 1.2.3 "HDD | 5–10 ms | 1–20 TB" (HTML lines 507, 520)
- **Category:** outdated
- **Problem:** As of late 2026, 3.5-inch HDDs of 22–30+ TB are standard retail and NAS products. Examples are the WD Red Pro and Seagate IronWolf Pro at 24–26 TB and the Seagate Exos M HAMR at 30–36 TB. The 20 TB upper bound dates from about 2020–2021. "Tipik" makes this a judgement call, so it is marked suspected.
- **Evidence:** Seagate Exos M 30 TB (HAMR) shipped in 2024; 24 TB NAS drives have been retail since 2023.
- **Reference:** Seagate and Western Digital product data sheets (reference, not fetched).
- **Correction:** "1–30 TB" in both the figure and the table.

### COMP1-14. Further-reading edition of Kurose & Ross is no longer current   [suspected] [low]
- **Location:** Bolum_01_04_Internet_Ders_Notu.html › 1.4.11 İleri okuma and 1.4.12 Kaynaklar › "Computer Networking: A Top-Down Approach (8. baskı, 2021)" (HTML lines 1884, 1899)
- **Category:** outdated
- **Problem:** Pearson published the 9th edition of Kurose & Ross in 2025. Citing the 8th edition as the current recommendation is out of date as of December 2026. The edition was not verified online, so this is marked suspected.
- **Evidence:** Publisher catalogue (not fetched).
- **Reference:** J. F. Kurose, K. W. Ross, Computer Networking: A Top-Down Approach, 9th ed., Pearson, 2025 (reference, not fetched).
- **Correction:** "9. baskı, Pearson, 2025", if confirmed against the publisher's page.

### COMP1-15. "Özet Tablo ise güncellenmez" may be outdated for Microsoft 365   [suspected] [low]
- **Location:** Bolum_03_02_Microsoft_Excel_Ders_Notu.html › 3.2.11.3 Özet Tablo › "formüller kaynak veri değişince kendiliğinden güncellenir, Özet Tablo ise güncellenmez … sağ tıklanıp Yenile denmelidir" (HTML line 1542). Also the summary line 1741, "kaynak değişince yenilenmelidir".
- **Category:** outdated
- **Problem:** The note says the workbook follows the Microsoft 365 interface (line 61), and it presents manual Refresh as always required. Microsoft has been rolling out PivotTable auto-refresh, first in Excel for the web (2023) and later in Excel for Windows through the Insider/Beta channel. With this feature, a PivotTable whose source is in the same workbook refreshes automatically when the source data changes. It can be switched off per PivotTable (PivotTable Analyze → Auto Refresh). Unless the current Microsoft 365 build still defaults to manual refresh, students using it will see behaviour that contradicts the note.
- **Evidence:** I recall Microsoft 365 Insider and Tech Community announcements of "PivotTable Auto Refresh", but I could not fetch them. I marked the finding suspected because I did not confirm its general-availability status and default setting as of December 2026.
- **Reference:** Microsoft 365 Insider blog / Microsoft Support, "Refresh PivotTable data" (reference not fetched).
- **Correction:** Qualify the statement: "Masaüstü Excel'in eski sürümlerinde Özet Tablo kaynak değişince kendiliğinden güncellenmez; sağ tık → Yenile gerekir. Microsoft 365'te aynı kitaptaki kaynağa bağlı Özet Tablolar Otomatik Yenile açıksa kendiliğinden güncellenir; dış kaynaklı Özet Tablolar için Yenile yine gerekir."

### COMP1-16. Word-count test answer says "son üç durumda" fail; with the usual naive rule four cases fail   [suspected] [low]
- **Location:** Bolum_01_05_Hesaplama_ve_Hesaplamali_Dusunme_Ders_Notu.html › 1.5.9 Kendini Dene › kelime sayısı sorusu › "Algoritma her boşlukta sayacı artırıyorsa son üç durumda yanlış sonuç verir." (HTML line 1311)
- **Category:** inconsistency
- **Problem:** The answer lists five tests: boş metin → 0, "Merhaba" → 1, "bir␣␣iki" → 2, "␣bir iki␣" → 2, and only spaces → 0. It then says a space-counting algorithm fails only the last three. The usual naive rule, words = spaces + 1, also fails the empty text (it gives 1). That makes four failures, and two of them are not among "the last three". If the counter starts at 0 and only counts spaces, "Merhaba" also fails (0). Neither reading gives exactly the last three.
- **Evidence:** Python check: `[s.count(' ')+1 for s in ['', 'Merhaba', 'bir  iki', ' bir iki ', '   ']]` → `[1, 1, 3, 4, 4]` against the expected `[0, 1, 2, 2, 0]`.
- **Reference:** The note itself.
- **Correction:** "Algoritma boşlukları sayıp 1 ekliyorsa boş metin ve son üç durumda yanlış sonuç verir."

Total: 16 (verified 12, suspected 4)

## COMP2

Scope: `files/computer/notlar/Bolum_05_…` through `Bolum_12_Ozyineleme_Ders_Notu.html` (8 files).

Method: every `<pre class="nt-code">` block was extracted (872 blocks) and compiled with JDK 21.0.3 (Temurin). Programs that read input were run with the inputs the text names. Compiler and JVM messages were compared with the stated output. Snippets were wrapped in a class to run them. Extra lines in the stated output that come from "denetim satırı" code not shown in the block were checked by hand. Arithmetic claims were recomputed: overflow values, call counts, Euclid steps, Fibonacci and Hanoi counts, `binarySearch` return values, Unicode code points, `compareTo` values, the `printf` HALF_UP cases and the locale outputs.

Almost all code and outputs match JDK 21 exactly. The differences I found are listed below.

---

### COMP2-1. The "Unicode escape" example program contains no Unicode escapes   [verified] [medium]
- **Location:** Bolum_05_Javaya_Giris_ve_Ilk_Program_Ders_Notu.html › 5.5.3 Kaçış dizisi tuzakları › "Unicode kaçışı, klavyede bulunmayan ya da dosya kodlaması yüzünden bozulma riski taşıyan karakterleri yazmak için kullanılır:" followed by `public class U` (HTML lines 706–714)
- **Category:** inconsistency / code
- **Problem:** The paragraph introduces program `U` as a demonstration of Unicode escapes. The program actually holds the literal characters `"Dağ"`, `"İstanbul"`, `"Çay"`. The raw HTML has no `\u` sequence. The example therefore shows nothing about `\u` escapes. It is also the exact case the paragraph warns about: it depends on the source encoding.
- **Evidence:** HTML lines 710–712 contain `System.out.println("Dağ");` and similar lines, with no `\u`. The output (Dağ / İstanbul / Çay) is what the literal characters produce.
- **Reference:** JLS SE 21 §3.3 (Unicode Escapes).
- **Correction:**
  ```java
  System.out.println("Dağ");      // Dağ
  System.out.println("İstanbul"); // İstanbul
  System.out.println("Çay");      // Çay
  ```
  The stated output stays the same.

### COMP2-2. NullPointerException messages show variable names that default `javac` does not produce   [verified] [medium]
- **Location:** Bolum_11_Dizgiler_Ders_Notu.html › 11.1.3 Dizgi oluşturma, boş dizgi ve null › output of `Olusturma` "…because \"yok\" is null" (HTML line 239). Also › 11.6.3 null güvenli karşılaştırma › output of `NullGuvenli` "…because \"x\" is null" (HTML line 1310).
- **Category:** code (wrong stated output) / inconsistency
- **Problem:** The text says these outputs come from JDK 21, but a class compiled with plain `javac` has no local-variable names. The helpful-NPE message then says `"<local4>"` and `"<local1>"`. The shown names appear only with `javac -g`. Chapter 10 (10.8.2, HTML lines 1488–1501) explains this difference itself. Chapter 11 gives no such warning, so a student who runs the program gets a different message than the one printed.
- **Evidence:** `javac Olusturma.java && java Olusturma` gives `…Cannot invoke "String.length()" because "<local4>" is null`. With `javac -g Olusturma.java` the message ends `because "yok" is null`. `NullGuvenli` gives `because "<local1>" is null`.
- **Reference:** JEP 358 (Helpful NullPointerExceptions): local names need `-g`. The note's own Chapter 10, 10.8.2.
- **Correction:** Either show `"<local4>"` / `"<local1>"`, or add one sentence: "(Program `javac -g` ile derlenmiştir; `-g` olmadan iletide `<local4>` görünür, bkz. Bölüm 10.8.2.)"

### COMP2-3. Claim that in Python lines before an error "can run" contrasts the wrong kind of error   [verified] [medium]
- **Location:** Bolum_05 › 5.7.1 Derleme hattı › "Python gibi bir dilde hatalı satırdan önceki satırlar çalışabilir. Java'da hatanın 50. satırda olması, 1. satırın da çalışmayacağı anlamına gelir." (HTML line 856)
- **Category:** misleading
- **Problem:** The paragraph is about compile errors: syntax and type errors (Tablo 5.16 shows the same split). Python also compiles the whole module to bytecode before running it. A syntax error on line 50 stops line 1 from running too, exactly as in Java. Only run-time errors (including Python's dynamic type errors) let earlier lines run, and Java behaves the same way for run-time errors. As written, the sentence teaches a false difference.
- **Evidence:** File `print("satir 1")` / `x = = 2`. `python p.py` prints only `SyntaxError: invalid syntax`. "satir 1" is never printed.
- **Reference:** Python Language Reference §9.1 (complete programs are parsed before execution); `py_compile` docs.
- **Correction:** "Python gibi bir dilde tip denetimi çalışma sırasında yapıldığı için, tipe aykırı bir satırdan önceki satırlar çalışmış olabilir; Java'da ise tip hatası da derlemede yakalanır ve hiçbir satır çalışmaz." (Or drop the Python comparison.)

### COMP2-4. Java 1.0 placed in 1995   [verified] [low]
- **Location:** Bolum_05 › 5.3.1 Java'nın doğuşu ve sürümleri › Şekil 5.5 timeline "1995 Java 1.0 Sun" (HTML line 261) and its caption "1995'te Java 1.0" (line 262)
- **Category:** reference / history
- **Problem:** Sun announced Java in May 1995 and released alpha/beta versions that year. JDK 1.0, the first stable "Java 1.0" release, came out on 23 January 1996. The running text ("Dil 1995'te Java adıyla yayımlandı") is defensible, but the figure label "Java 1.0" is not.
- **Evidence / Reference:** Sun Microsystems press release, "Sun Microsystems Announces Release of Java 1.0" (23 Jan 1996). Oracle, "Java SE Release history" (reference, not fetched).
- **Correction:** Figure: "1995 / Java duyuruldu / Sun" and add "1996 / JDK 1.0". Caption: "1995'te Java'nın duyurulması, 1996'da JDK 1.0".

### COMP2-5. Summary lists `\u` among escape sequences   [verified] [low]
- **Location:** Bolum_05 › 5.13 Özet › "Kaçış dizileri (\n, \t, \", \\, \', \u) dizgiye özel karakterler koyar." (HTML line 1654)
- **Category:** misleading
- **Problem:** In Java, `\uXXXX` is not an escape sequence of a string literal (JLS §3.10.7). It is a Unicode escape that is translated before tokenizing (JLS §3.3), so it does not behave like `\n`. For example, `"A\u000AB"` does not compile: `\u000A` becomes a real line break inside the literal. Section 5.5.3 rightly gives it a separate name ("Unicode kaçışı"), but the summary puts it in the same list.
- **Evidence:** `System.out.println("A\u000AB");` gives `error: unclosed string literal`, whereas `"A\nB"` prints two lines.
- **Reference:** JLS SE 21 §3.3, §3.10.7.
- **Correction:** "Kaçış dizileri (\n, \t, \", \\, \') dizgiye özel karakterler koyar; \u ile yazılan Unicode kaçışı ise derlemenin en başında karaktere çevrilir."

### COMP2-6. "nextInt() … rakam olmayan ilk karakterde durur" is not how Scanner works   [verified] [low]
- **Location:** Bolum_06_Degiskenler_Veri_Tipleri_ve_Islecler_Ders_Notu.html › 6.5.2 Girdi tamponu adım adım › "nextInt() sayının rakamlarını okur ve rakam olmayan ilk karakterde durur. Bu karakter kullanıcının bastığı Enter'dır…" (HTML line 1555)
- **Category:** misleading
- **Problem:** `Scanner.nextInt()` reads the next whitespace-delimited token and requires the whole token to be an integer. It does not stop at the first non-digit. For input `20abc` it throws `InputMismatchException`; it does not return 20 and leave `abc`. The conclusion about the newline staying in the buffer is right, but the rule given is wrong.
- **Evidence:** `echo 20abc | java NI` (calls `nextInt()`) gives `Exception in thread "main" java.util.InputMismatchException`.
- **Reference:** Java SE 21 API, `java.util.Scanner#nextInt()`: "scans the next token of the input as an int… InputMismatchException if the next token does not match the Integer regular expression".
- **Correction:** "nextInt() boşluk ve satır sonlarıyla ayrılmış sıradaki parçayı (token) okur ve onu sayıya çevirir; parçanın arkasındaki ayırıcıya, burada Enter'a dokunmaz."

### COMP2-7. Widening chain described as lossless   [verified] [low]
- **Location:** Bolum_09_Metotlar_Ders_Notu.html › 9.7.2 Derleyici hangi metodu seçer? › "Bir tip, bilgi kaybetmeden daha geniş bir tipe dönüştürülebilir: char → int → long → float → double." (HTML line 1064)
- **Category:** misleading / inconsistency
- **Problem:** int → float and long → float (and long → double) are widening conversions that can lose precision. Chapter 6.3.1 of the same course shows this (123456789 → 123456792). The sentence contradicts that.
- **Evidence:** `float f = 123456789; (int) f` gives 123456792 (Chapter 6 output, re-run).
- **Reference:** JLS SE 21 §5.1.2: widening from int/long to float, or long to double, "may result in loss of precision".
- **Correction:** "Bir tip, daha geniş aralıklı bir tipe kendiliğinden dönüştürülebilir (char → int → long → float → double); long/int → float geçişinde basamak kaybı olabileceği Bölüm 6'da görülmüştü."

### COMP2-8. 365.2425 days given as the Earth's orbital period   [verified] [low]
- **Location:** Bolum_07_Kosullu_Ifadeler_Ders_Notu.html › 7.9.3 Artık yıl › "Dünya Güneş'in çevresindeki bir turu yaklaşık 365,2425 günde tamamlar." (HTML line 1450)
- **Category:** technical error
- **Problem:** 365.2425 days is the mean length of the Gregorian calendar year, which the 4/100/400 rule produces. The tropical year is about 365.2422 days; the sidereal orbit is about 365.2564 days. The sentence reverses cause and effect.
- **Evidence:** 365 + 1/4 − 1/100 + 1/400 = 365.2425 (Python). Tropical year ≈ 365.24219 d.
- **Reference:** Explanatory Supplement to the Astronomical Almanac (3rd ed., 2013), Ch. 15 Calendars (not fetched).
- **Correction:** "Mevsim yılı yaklaşık 365,2422 gündür. Gregoryen takvimin kuralı ortalama yılı 365,2425 güne getirerek bu fazlalığı dengeler:"

### COMP2-9. `BicimEksik` output layout: exception shown on a new line   [verified] [low]
- **Location:** Bolum_11 › 11.10 printf ile biçimleme › output of `BicimEksik` "Ada ve" / "Exception in thread …MissingFormatArgumentException" (HTML lines 2222–2223)
- **Category:** code (stated output)
- **Problem:** `printf("%s ve %s%n", "Ada")` writes `"Ada ve "` with no line break before it throws (`System.out` auto-flushes on byte-array writes). On a console the stderr text therefore continues on the same line: `Ada ve Exception in thread "main" …`. The two-line form suggests a newline that the program never prints.
- **Evidence:** JDK 21 run (stdout and stderr merged): `Ada ve Exception in thread "main" java.util.MissingFormatArgumentException: Format specifier '%s'`.
- **Reference:** Java SE 21 API, `PrintStream` (autoFlush semantics), `Formatter`.
- **Correction:** Show `Ada ve Exception in thread "main" java.util.MissingFormatArgumentException: Format specifier '%s'` on one line, or add "(çıktı ve hata metni aynı satırda görünür)".

---

Verified without findings (for the author's information, not counted): all main-signature messages (Tablo 5.4), javac/JVM error texts in Chapters 5, 7 and 9, the `javap` listings (Topla/Carp/Cikar), every overflow and narrowing value in Chapter 6, all `printf`/locale outputs (en_US and tr_TR), the Chapter 8 trace values (double counter, 2147483649/2147483650 turns, 13!, F92/F93, 1024→1410065408, 46,339 trials), the Chapter 10 Arrays/binarySearch results, the Chapter 11 compareTo/Collator/Locale/Unicode outputs, and the Chapter 12 call counts (fib 2·F(n+1)−1, memo 2n−1, Hanoi, merge sort 2047/11/5120, Euclid 44 calls for F45/F44, C(n,k) 2·C−1).

Total: 9 (verified 9, suspected 0)

# Algoritmalar

## ALG

Scope: all 11 `files/algorithms/notlar/Bolum_*_Ders_Notu.html`. All Java code compiled and run on JDK 21; every worked example, trace table and Kendini Dene answer re-traced (Python/Java). Bölüm 01, 05 and 07 had no problems (Bölüm 01 checks included: Tables 1.2/1.3 values, Example 1.3 crossover n = 144, asalMi traces and the 84 wrong results of the buggy bound below 100 000, permutation output/16 and 65 calls, Ç(n) = 2F(n+1) − 1 values, fibBellek 2n − 1, F(92) limit, all ebob traces, Lamé bound and the 14-division maximum for a > b < 1000). All findings are low severity; no high/medium problems were found.

### ALG-1. Jump search: the code makes up to n/m + m probes, not n/m + m − 1 as claimed   [verified] [low]
- **Location:** Bolum_04_Arama_Algoritmalari_Ders_Notu.html › 4.6.4 Neden √n? › "Doğrusal aşamada bloğun içinde en fazla m − 1 öğe taranır; bloğun son öğesine zaten bakılmıştı." (HTML line 1198), Teorem 4.4 (line 1204), Tablo 4.14 (lines 1218–1220), "m = 50 seçilirse en kötü durum 200 + 49 = 249" (line 1225), Özet (line 1448), Kendini Dene answer "25/5 + 4 = 9 … 20 + 19 = 39 … 400/10 + 9 = 49" (line 1524)
- **Category:** inconsistency
- **Problem:** The note's own `atlayarakAraBul` starts the linear scan at the block start (`konum`) and keeps going until it reaches an element that is not smaller than the target. That scan includes the block's last element again, which the jump phase already probed. The note says this itself for 47 in 4.8.2 (probes 2, 5, 3, 4, 5, with index 5 probed twice). If the target is the last element of the last block, the code probes n/m block ends and then all m cells of that block, so it makes n/m + m = 2√n probes. The "m − 1" in f(m), the value 2√n − 1, and every number derived from them are therefore off by one for the code as printed.
- **Evidence:** I instrumented the code to count probes and tried every key on arrays `2i`. For n = 100 the maximum is **20** (key 197, the last element of the last block), not 19. For n = 10,000 the maximum is **200**, not 199. The argmin m = √n and the O(√n) bound still hold.
- **Reference:** Shneiderman, CACM 21(10), 1978 (reference, not fetched). The issue is internal to the note: the analysis and the code disagree.
- **Correction:** Either (a) keep the code and write f(m) = n/m + m, giving 2√n. Then Table 4.14 becomes 20 / 200 / 2,000, the m = 50 case becomes 200 + 50 = 250, and the Kendini Dene answers become 10, 40 and 50. Or (b) keep the analysis and make the code skip the block end. For example, scan `while (konum < Math.min(atlama, n) - 1 && dizi[konum] < eleman) konum++;` and then test `dizi[konum] == eleman`. In that case the 47 row of Table 4.18 also changes (to 2, 5, 3, 4 and then 5 only if needed).


### ALG-2. "Bayraklı kabarcık sıralaması, dizi sıralandıktan sonra her zaman bir tur daha yapar" is false   [verified] [low]
- **Location:** Bolum_03_Siralama_Algoritmalari_Ders_Notu.html › 3.2.4 Kod izleme: [5, 1, 9, 2, 10] › "Bu yüzden bayraklı kabarcık sıralaması, dizi sıralandıktan sonra her zaman bir tur daha yapar." (HTML line 426)
- **Category:** technical error
- **Problem:** The outer loop runs at most n − 1 passes. If the array first becomes sorted during pass n − 1, the loop ends with no extra swap-free pass. This happens on every reverse-sorted input, and on inputs such as [2, 3, 4, 5, 1] from the note's own Kendini Dene. The note's own Table 3.4 relies on this: its worst case counts exactly n(n − 1)/2 comparisons, with no extra pass. A sorted input is also detected in its first pass, with no "extra" pass after it.
- **Evidence:** Hand trace of the given code on [3, 2, 1]: pass 0 gives [2, 1, 3], pass 1 gives [1, 2, 3], then i = 2 is not < n − 1 = 2 and the loop exits. That is 3 comparisons = n(n − 1)/2 and no confirming pass. The Java run on reversed 1..6 gives 15 comparisons = 5 + 4 + 3 + 2 + 1, again with no extra pass.
- **Reference:** Knuth, TAOCP Vol. 3, §5.2.2 (bubble sort pass analysis); the note's own Table 3.4 and Kendini Dene 2.
- **Correction:** "Bu yüzden bayraklı kabarcık sıralaması, dizi n − 1'inci turdan önce sıralanmışsa, sıralı olduğunu anlamak için bir tur daha yapar."


### ALG-3. The "about 27 augmentations" figure contradicts the note's own O(V·E) proof   [verified] [low]
- **Location:** Bolum_08_Ag_Akisi_Ders_Notu.html › 8.5.2 Karmaşıklık: O(V · E²) › "V = 6, E = 9 olan ağlarda sınır yaklaşık 27 artışa izin verir" (HTML line 784); proof at HTML line 781
- **Category:** inconsistency
- **Problem:** The proof two paragraphs earlier says three things:
  - each edge becomes critical at most about V/2 times;
  - the residual network has at most 2E edges;
  - so there are at most V·E augmentations.

  With V = 6 and E = 9 that is 54, not 27. The number 27 = (V/2)·E is CLRS's count, which charges criticality to the E edges/pairs of the original graph, not to 2E residual edges. The same paragraph also says "pratikte artış sayısı V · E'nin çok altında kalır", which points to 54.
- **Evidence:** V·E = 6·9 = 54; (V/2)·2E = 54; (V/2)·E = 27.
- **Reference:** CLRS 4th ed., Theorem 24.8 / proof (each of the |E| edges is critical at most |V|/2 times, so O(VE)).
- **Correction:** Use one count throughout. Either write "V = 6, E = 9 olan ağlarda ispattaki sayım (her biri en çok V/2 kez kritik olan 2E artık kenar) V · E = 54 artışa izin verir", or change the proof to count original edge pairs (E pairs × V/2 = 27) and keep 27.


### ALG-4. Interpolation search code still overflows in int for keys of mixed sign   [verified] [low]
- **Location:** Bolum_04 › 4.5.2 Kod: araDegerArama() › `long pay = (long) (aranan - dizi[bas]) * (son - bas);` and `(pay / (dizi[son] - dizi[bas]))` (HTML lines 1043–1044); 4.5.4 "Bu yüzden koddaki pay long türündedir ve çarpım long ile yapılır" (line 1105)
- **Category:** code
- **Problem:** The cast applies only after the int subtraction `aranan - dizi[bas]`. The denominator `dizi[son] - dizi[bas]` is also computed in int. If the key range is wider than 2³¹ − 1, as it can be with negative keys, both differences overflow. The computed index then falls outside [bas, son], and the "the range check guarantees the index stays inside" argument fails.
- **Evidence:** `araDegerArama({-2000000000, -1000000000, 0, 1000000000, 2000000000}, 5, 0)` threw `ArrayIndexOutOfBoundsException: Index -27`. Searching for −1e9 and 1e9 gave indices −13 and 17. With 3 elements {−2e9, 0, 2e9}, searching for 0 gave index −13.
- **Reference:** JLS §15.18.2 (int arithmetic wraps silently).
- **Correction:** `long pay = ((long) aranan - dizi[bas]) * (son - bas); long payda = (long) dizi[son] - dizi[bas]; int indis = bas + (int) (pay / payda);`. Alternatively, state that the code assumes keys whose range fits in an int.


### ALG-5. The definition of in-place (O(1) extra memory) contradicts calling quicksort in-place   [verified] [low]
- **Location:** Bolum_03_Siralama_Algoritmalari_Ders_Notu.html › 3.1.3 Değerlendirme ölçütleri › "Yalnız birkaç değişkenle, yani O(1) ek bellekle çalışan algoritmaya yerinde (in-place) sıralama denir." (HTML line 270). This conflicts with 3.7.8 › "Hızlı sıralama yerindedir: yalnız özyineleme yığını için ek bellek kullanır, ortalamada O(log n)" (HTML line 1260) and with Tablo 3.29, where Hızlı has "O(log n)* | … | Yerinde: Evet" (HTML line 1763).
- **Category:** inconsistency
- **Problem:** Under the note's own definition, an algorithm that needs Θ(log n) (or, without the small-side trick, Θ(n)) stack space is not in-place. Yet the note classifies quicksort as in-place in the text and in the summary table. Students applying the definition get the opposite answer from the table.
- **Evidence:** Compared the definition at line 270 with lines 1260 and 1763 of the same note.
- **Reference:**
  - CLRS 4th ed., §2.1 and Ch. 7 intro: in-place means only a constant number of elements are stored outside the array; quicksort is still called in-place because its stack holds indices, not elements.
  - Sedgewick–Wayne 4th ed., §2.5 (Table "Performance characteristics of sorting algorithms"): in-place means at most c·log N extra memory.
- **Correction:** Change line 270 to: "Girdi dizisinin dışında yalnız birkaç değişken (ve en çok O(log n) boyutlu bir özyineleme yığını) kullanan algoritmaya yerinde (in-place) sıralama denir." Alternatively keep the O(1) definition and add to 3.7.8: "Bu anlamda hızlı sıralama, yığını O(log n) olduğu için ancak geniş tanımla yerindedir."


### ALG-6. KMP is said never to do more comparisons than brute force; false when there is no occurrence   [verified] [low]
- **Location:** Bolum_09_Dizgi_Eslestirme_ve_Sikistirma_Ders_Notu.html › 9.6 Eşleştirme algoritmalarının karşılaştırması › "Birincisi, KMP kaba kuvvetten hiçbir zaman kötü değildir." (HTML line 1191)
- **Category:** misleading
- **Problem:** The note counts comparisons its own way: each character pair once (Tablo 9.14 caption). Under that count KMP *can* make more comparisons than brute force. Brute force stops after alignment n − m. KMP keeps reading the last m − 1 text characters even when they cannot complete a match. When the pattern does not occur, KMP can therefore be strictly worse.
- **Evidence:** I ran a Python enumeration over all texts of length ≤ 10 and patterns of length ≤ 4 on the alphabet {a,b}, counting comparisons the way the note does. It found 23 132 (text, pattern) pairs where KMP > brute force, and every one is a no-occurrence case. Minimal example: T = "ab", P = "ba". Brute force makes 1 comparison (a≠b). KMP makes 2: it compares b with a, then b with b, q = 1, and the text ends. A clearer example: T = "xxxxab", P = "abc". Brute force makes 4 comparisons, KMP makes 6. When an occurrence exists, I found no counterexample within the same range.
- **Reference:** CLRS 4th ed., §32.4 (KMP is Θ(n) in the worst case; it is not compared instance-by-instance with the naive matcher).
- **Correction:** "Birincisi, ilk geçiş bulunana kadar KMP kaba kuvvetten hemen hiç kötü değildir; örüntü metinde hiç geçmiyorsa KMP metnin son m − 1 karakterini de okuduğu için birkaç karşılaştırma fazla yapabilir (ör. T = "xxxxab", P = "abc": kaba kuvvet 4, KMP 6). Kazancı, …"


### ALG-7. Comparator overflow is blamed on SONSUZ, but with non-negative distances `a[1] - b[1]` cannot overflow   [verified] [low]
- **Location:** Bolum_06_En_Kisa_Yol_Algoritmalari_Ders_Notu.html › 6.2.6 Java kodu ve izleme › "Uzaklıklardan biri SONSUZ olsaydı a[1] - b[1] taşabilir ve yanlış işaret verebilirdi" (HTML line 498). The same problem appears in › 6.11 Kendini Dene › "Örneğin Integer.MAX_VALUE - (-1) negatif bir sayıya döner" (HTML line 1633).
- **Category:** misleading
- **Problem:** The note says the subtraction comparator would overflow if a queue entry carried `SONSUZ` (= `Integer.MAX_VALUE`). In Dijkstra every key is ≥ 0. For any a, b in [0, MAX_VALUE], a − b lies in [−MAX_VALUE, MAX_VALUE] ⊂ [MIN_VALUE, MAX_VALUE], so it never overflows, even when one key is `MAX_VALUE`. Overflow needs operands of opposite sign and large magnitude. The self-test answer shows this: its example `MAX_VALUE - (-1)` uses a key of −1, which cannot occur in Dijkstra, since negative weights are excluded. Students take away a wrong reason for the advice. The advice itself (use `Integer.compare`) is still good.
- **Evidence:** Interval arithmetic as above. `Integer.MAX_VALUE - 0 = 2147483647` and `0 - Integer.MAX_VALUE = -2147483647`, and both are representable. An overflow needs something like `MAX_VALUE - (-1)`.
- **Reference:** Java Language Specification SE 21, §15.18.2 (integer addition/subtraction wraps on overflow); `Integer.compare` Javadoc.
- **Correction:** Line 498: "Karşılaştırıcıdaki çıkarma işlemi bir taşma tuzağı taşır: anahtarlar zıt işaretli ve büyükse (örneğin biri büyük pozitif, öbürü negatif) a[1] − b[1] taşar ve yanlış işaret verir. Dijkstra'da bütün uzaklıklar negatif olmadığı için bu kodda sorun çıkmaz; yine de genel bir alışkanlık olarak Integer.compare(a[1], b[1]) ya da Comparator.comparingInt(a -> a[1]) yazmak daha güvenlidir." Line 1633 (question and answer): rephrase so that the problem is a comparator applied to keys of mixed sign (for example, the same comparator reused for Bellman-Ford keys or other signed keys), not a `MAX_VALUE` entry in Dijkstra's queue.


### ALG-8. The example for "Durum 2 ve 3'te O yetmez" does not match the conclusion of either case   [verified] [low]
- **Location:** Bolum_02_Algoritma_Karmasikligi_Ders_Notu.html › 2.5.2 Üç durum › "Örneğin f(n) = 1 de O(n2)'dir; ama T(n) = T(n/2) + 1 bağıntısının çözümü Θ(n2) olamaz." (HTML line 1045)
- **Category:** misleading
- **Problem:** The paragraph argues that Case 2 and Case 3 need Θ/Ω rather than only O. The counter-example is meant to show this, but it shows no wrong conclusion that a weakened Case 2 or Case 3 would actually give.
  - In T(n) = T(n/2) + 1, log_b a = 0. A weakened Case 2 would need c = 0, and then f = 1 = O(n⁰) gives the correct Θ(log n).
  - Taking c = 2 (a Case 3 setting), the conclusion of Case 3 is Θ(f(n)) = Θ(1), not Θ(n²).
  - No case of Theorem 2.1 returns Θ(n^c) for c > log_b a, so "Θ(n²) olamaz" refutes a conclusion that nothing produces. A student could come away thinking that Case 3 yields Θ(n^c).
- **Evidence:** Compared the paragraph with Teorem 2.1 and Tablo 2.16 in the same note: Case 3 gives Θ(f(n)), and Case 2 needs c = log_b a.
- **Reference:** CLRS 4th ed., §4.5, Theorem 4.1 (master theorem) and the discussion after it.
- **Correction:** Replace the two example sentences with: "Örneğin T(n) = 4T(n/2) + 1'de log₂ 4 = 2 ve f(n) = 1 = O(n²)'dir; Durum 2 yalnız O ile yetinseydi Θ(n² log n) verirdi, oysa çözüm Θ(n²)'dir. Benzer biçimde T(n) = T(n/2) + 1'de f(n) = 1 = O(n) olduğu hâlde Durum 3'ün sonucu Θ(f(n)) = Θ(1) yanlış olurdu; çözüm Θ(log n)'dir."


### ALG-9. Linear-time suffix-array construction wrongly said to be possible only since DC3/SA-IS   [verified] [low]
- **Location:** Bolum_10_Ileri_Dizgi_Algoritmalari_Ders_Notu.html › 10.7.2 Oluşturma yöntemleri › "Doğrusal zamanlı kurulum ancak DC3 ve SA-IS gibi sonraki algoritmalarla mümkün olmuştur." (HTML line 1460)
- **Category:** misleading / reference
- **Problem:** A suffix array could already be built in O(n) time (for constant-size alphabets) long before 2003. You build the suffix tree in linear time (Weiner 1973, McCreight 1976, Ukkonen 1995) and read the leaves in lexicographic DFS order. Farach (1997) extended this to integer alphabets. What appeared in 2003 was *direct* linear-time construction without a suffix tree: Kärkkäinen–Sanders (DC3), Ko–Aluru and Kim–Sim–Park–Park. SA-IS followed in 2009. As written, the sentence teaches that linear-time SA construction was impossible before 2003. Chapter 11 of the same course (11.8.6) itself presents Ukkonen's O(n) suffix tree, which yields the suffix array directly.
- **Evidence:** Gusfield 1997, §7.14 ("Suffix arrays", built from the suffix tree in linear time); Manber & Myers 1993, introduction (mention the suffix-tree route); Kärkkäinen & Sanders, ICALP 2003 (they present DC3 as a *direct* linear-time method).
- **Reference:** D. Gusfield, *Algorithms on Strings, Trees, and Sequences*, 1997, §7.14; J. Kärkkäinen, P. Sanders, "Simple Linear Work Suffix Array Construction", ICALP 2003 (reference, not fetched).
- **Correction:** "Önek ikiye katlama yöntemleri O(n log n) zamanlıdır, doğrusal değildir. Doğrusal zamanlı kurulum, sonek ağacı (Weiner 1973, McCreight 1976, Ukkonen 1995) kurulup yaprakları sözlüksel sırada okunarak eskiden beri mümkündü; sonek ağacına gerek duymayan doğrudan doğrusal algoritmalar ise 2003'te (DC3 ve benzerleri) ve 2009'da (SA-IS) geldi."


### ALG-10. bzip2 pipeline described with BWT as the first stage; the initial RLE stage is omitted   [verified] [low]
- **Location:** Bolum_10_Ileri_Dizgi_Algoritmalari_Ders_Notu.html › 10.8.5 Sıkıştırmadaki yeri › "Yaygın bzip2 programı BWT'yi dört aşamalı bir zincirin başında kullanır" (HTML line 1750; repeated in 10.10 Özet, line 1821: "bzip2'nin ilk adımıdır: BWT → öne taşı → RLE → Huffman")
- **Category:** technical error (minor)
- **Problem:** In bzip2 the BWT is not the first stage. The input first goes through a run-length encoding step (runs of 4–255 identical bytes), a leftover from bzip2's design. Only then come BWT, MTF, the zero-run encoding (RUNA/RUNB) and Huffman coding. The note's later description of the RLE after MTF ("MTF'nin ürettiği uzun 0 dizileri burada kısalır") is correct. Only the claims that BWT is "the first step" and that the chain has four stages are inaccurate.
- **Evidence:** bzip2 format / Seward's documentation: stages are RLE1 → BWT → MTF → RLE2 (RUNA/RUNB) → Huffman (multiple tables, selectors).
- **Reference:** J. Seward, bzip2 source and manual (bzip2.org; reference, not fetched); Wikipedia "bzip2" compression-stack section (reference, not fetched).
- **Correction:** line 1750: "bzip2 programında BWT, zincirin çekirdek adımıdır (girdi önce kısa bir çalışma uzunluğu kodlamasından geçer):". Özet: "bzip2'nin çekirdek adımıdır: (RLE →) BWT → öne taşı → RLE → Huffman."


### ALG-11. The CLRS trace network is the 2nd-edition version, but it is attributed to the 4th edition   [verified] [low]
- **Location:** Bolum_08_Ag_Akisi_Ders_Notu.html › 8.5.4 Kod izleme: bfs(s, t, ata) › "Bu ağ Cormen ve arkadaşlarının kitabındaki klasik örnektir" (HTML line 839) and Şekil 8.17 caption (HTML line 843); 8.13 İleri okuma › "(4. baskı, 2022), Bölüm 24 … notun Edmonds-Karp izleme ağı bu kitaptandır" (HTML line 1564)
- **Category:** reference
- **Problem:** Şekil 8.17 has both 1→2 (capacity 10) and 2→1 (capacity 4). That is the figure from CLRS 2nd ed. (Fig. 26.1). Since the 3rd edition, CLRS forbids antiparallel edges. In the 3rd and 4th editions (Fig. 26.1 / Fig. 24.1) the v1→v2 edge of capacity 10 was removed, leaving 9 edges. The note says this network comes from the 4th edition, Chapter 24, and that is not exact. The max flow (23) and the Edmonds-Karp trace in the note are unaffected: the 1→2 edge carries no flow.
- **Evidence:** The CLRS 3rd/4th ed. flow-network figure lists s→v1 16, s→v2 13, v2→v1 4, v1→v3 12, v3→v2 9, v2→v4 14, v4→v3 7, v3→t 20, v4→t 4, with no v1→v2. §24.1 (4th ed.) explicitly assumes no antiparallel edges. The note's matrix code handles antiparallel edges anyway. Reference not fetched.
- **Reference:** CLRS 2nd ed. Fig. 26.1; CLRS 3rd ed. Fig. 26.1 and §26.1 "Modeling problems with antiparallel edges"; CLRS 4th ed. Fig. 24.1, §24.1 (not fetched).
- **Correction:** "Bu ağ, Cormen ve arkadaşlarının kitabındaki klasik örneğin 2. baskıdaki biçimidir (3. ve 4. baskıda 1 → 2 kenarı çıkarılmıştır, çünkü kitap ters yönlü kenar çiftlerine izin vermez; maksimum akış yine 23'tür)." In §8.13, use "notun Edmonds-Karp izleme ağı bu kitabın örneğine dayanır".


### ALG-12. Chaining "≈ 1 + α" for unsuccessful search is not Knuth's formula, so the table values and the "≈27 kat" comparison are off   [suspected] [low]
- **Location:** Bolum_04 › 4.4.9 Yük faktörü ve karmaşıklık › "Knuth, … şu yaklaşık formülleri verir" and Tablo 4.11, row "Zincirleme | ≈ 1 + α/2 | ≈ 1 + α | 1,25 / 1,5 | 1,45 / 1,9" (HTML lines 965–972), and "doğrusal yoklamada başarısız arama zincirlemeden yaklaşık 27 kat pahalıdır" (line 978)
- **Category:** reference
- **Problem:** The formulas are attributed to Knuth, but Knuth's separate-chaining result for unsuccessful search is C′ ≈ α + e^(−α), not 1 + α. Knuth counts looking at an empty list as one probe: 1.11 at α = 0.5 and 1.31 at α = 0.9. The "1 + α" form comes from CLRS Thm 11.1, Θ(1 + α). There it is running time: the 1 is computing the hash and α is the expected number of list elements examined. The note defines a probe as comparing against a stored key, and Örnek 4.8 counts 3 comparisons for a 3-element list. Under that definition the expected count is α (0.5 and 0.9), not 1 + α. So the 1.5 / 1.9 entries match neither convention exactly. The "27 kat" ratio (50.5 / 1.9) would become about 39× with Knuth's values, or about 56× in key comparisons.
- **Evidence:** Recomputed: α + e^(−α) = 1.107 (α = 0.5) and 1.307 (α = 0.9). 50.5 / 1.307 ≈ 38.6.
- **Reference:** Knuth, TAOCP Vol. 3, 2nd ed., §6.4, separate-chaining analysis (reference, not fetched). CLRS 4th ed., §11.2, Theorem 11.1–11.2.
- **Correction:** Either cite CLRS and say "expected time Θ(1 + α), of which α list elements are examined", or use Knuth's value: unsuccessful ≈ α + e^(−α), with table values 1,11 (α = 0,5) and 1,31 (α = 0,9). In that case change "yaklaşık 27 kat" to "yaklaşık 39 kat".


### ALG-13. KMP history: Morris alone conceived the algorithm; Pratt's part was not a joint 1970 discovery with Morris   [suspected] [low]
- **Location:** Bolum_09_Dizgi_Eslestirme_ve_Sikistirma_Ders_Notu.html › 9.3 Knuth-Morris-Pratt algoritması › "James H. Morris ve Vaughan Pratt algoritmayı 1970'te birlikte buldu. Donald Knuth da aynı fikre otomatlar kuramından bağımsız olarak ulaştı." (HTML line 417)
- **Category:** reference
- **Problem:** The historical remarks in the 1977 SIAM paper tell it differently:
  - Morris conceived the algorithm on his own (1969–70, while writing a text editor).
  - Knuth independently derived it from Cook's two-way pushdown automaton result.
  - Pratt worked with Knuth on simplifying and analysing that version.
  - Morris and Pratt then wrote the 1970 technical report together.

  The note says Morris and Pratt found it jointly, which is not accurate.
- **Evidence:** This is from memory of KMP (1977) §7 "Historical remarks" and the standard secondary accounts (e.g. "conceived by James H. Morris and independently discovered by Donald Knuth a few weeks later; Morris and Pratt published a technical report in 1970"). I did not fetch the source.
- **Reference:** D. E. Knuth, J. H. Morris, V. R. Pratt, "Fast Pattern Matching in Strings", SIAM J. Comput. 6(2), 1977, §7 (not fetched).
- **Correction:** "Algoritmayı James H. Morris 1970 dolaylarında bir metin düzenleyici yazarken buldu ve Vaughan Pratt ile bir teknik raporda tanımladı. Donald Knuth aynı fikre otomatlar kuramından bağımsız olarak ulaştı ve Pratt ile birlikte geliştirdi. Üçü sonuçlarını 1977'de ortak bir makalede yayımladı."


Total: 13 (verified 11, suspected 2)

# İşletim Sistemleri

## OS1

Scope: `files/os/notlar/Bolum_01_Giris` … `Bolum_08_Bellek_Yonetimi` (`*_Ders_Notu.html`).

What I recomputed with Python (all of these matched the notes):
- Every scheduling Gantt chart and average in Chapter 5: FCFS, non-preemptive SJF, SRTF, preemptive priority, RR for q = 2…6 and 9 (Table 5.14), the Silberschatz RR q = 20 set, the dataset P1 6/P2 3/P3 1/P4 7 for q = 1…7, both MLFQ examples and the exercise, stride (Examples 5.14 and 5.15 and the exercise), the exponential average for α = 0.25, 0.5 and 0.75, the lottery unfairness figures (0.82 and 0.94), CFS 10,000 ticks (7535/2465), and the RM/EDF schedules and Liu–Layland bounds.
- Chapter 7: the banker's safety and request traces (T1, T3, T0 and T4 requests), the count of 16 safe sequences, the detection examples (Tanenbaum Fig. 6‑7 and its variant, Example 7.3) and the n(k−1)+1 bounds.
- Chapter 6: the interleaving counts (20, 6, 90 and the 48/36/6 split), the priority-inversion timelines, the semaphore, barrier, bounded-buffer, Peterson and bounded-waiting CAS traces, and the approximate counter.
- Chapter 8: all of the paging and segmentation arithmetic (Tanenbaum MMU, Silberschatz 4‑byte pages and valid/invalid, x86‑64 index split of 0x00007FFE12345678, two-level split, hashed and inverted tables, OSTEP-style segment registers), TLB LRU trace, EAT, √(2se), cache traces, first/best/worst/next fit (Silberschatz exercise and the second sequence), buddy, compaction, bitmap and malloc tables.
- Chapters 1–4: the multiprogramming timelines, 1−pⁿ, Amdahl and Gustafson tables, the fork, pipe and fd traces, and the fork-join traces.

No errors were found in any worked number. The findings below are all minor technical or currency points.

---

### OS1-1. The `lock xadd` claim for an atomic increment whose result is not used   [verified] [low]
- **Location:** Bolum_06_Senkronizasyon_Ders_Notu.html, in two places:
  - › 6.6.1 Atomik değişkenler › "Bu türde sayac++ ifadesi bile atomiktir; x86'da lock xadd, ARMv8.1'de ldadd komutuna derlenir" (HTML line ~1102)
  - › 6.5.5 CAS ile atomik artırma › "x86 bunu döngüsüz tek bir LOCK XADD komutuyla yürütür" (HTML line ~1026)
- **Category:** misleading
- **Problem:** Compilers emit `xadd` only when the old value is used. A statement-level `sayac++;` or `atomic_fetch_add(v, 1);` whose result is discarded compiles to `lock add` (or `lock inc`) on x86‑64. `lock xadd` appears only when the old value is needed, for example `x = atomic_fetch_add(...)`. The note's own examples discard the result.
- **Evidence:** I compiled `atomic_int sayac; void f(void){sayac++;} void g(void){atomic_fetch_add(&sayac,1);} int h(void){return atomic_fetch_add(&sayac,1);}` with `python -m ziglang cc -std=c17 -O2 -S -target x86_64-linux-gnu`. The output was `f: lock addl $1,(%rax)`, `g: lock addl $1,(%rax)` and `h: lock xaddl %eax,(%rcx)`. GCC behaves the same way.
- **Reference:** Intel SDM Vol. 2 (ADD/XADD with the LOCK prefix); the output of any x86‑64 compiler.
- **Correction:** "…x86'da tek bir LOCK önekli komuta (sonuç kullanılmıyorsa `lock add`, eski değer gerekiyorsa `lock xadd`), ARMv8.1'de `ldadd`'e derlenir." In 6.5.5: "x86 bunu döngüsüz tek bir LOCK önekli komutla (LOCK ADD ya da eski değer gerekiyorsa LOCK XADD) yürütür."

### OS1-2. `double_rq_lock` is no longer ordered by memory address   [suspected] [low]
- **Location:** Bolum_07_Kilitlenme_Ders_Notu.html › 7.7.7 Kilit sıralaması pratikte › "Linux çekirdeği de aynı yöntemi kullanır: aynı türden iki kilidi bellekteki adres sırasıyla alır. Çizelgeleyicinin iki çalışma kuyruğunu birlikte kilitleyen double_rq_lock fonksiyonu buna örnektir." (HTML line ~1473)
- **Category:** outdated
- **Problem:** Older kernels ordered the two runqueue locks with `if (rq1 < rq2)`, which is address order. Since Linux 5.14 (2021, the core-scheduling work), `double_rq_lock()` uses `rq_order_less()`. That function orders by `rq->core->cpu` and then `rq->cpu`, so the order is by CPU number, not by address. The general principle is still correct: one global order. Only the example's description is stale.
- **Evidence:** From memory of `kernel/sched/sched.h` (`rq_order_less`) and `double_rq_lock` in current mainline; not fetched.
- **Reference:** Linux source, kernel/sched/sched.h, `rq_order_less()` / `double_rq_lock()` (v5.14+) — reference (not fetched).
- **Correction:** "…aynı türden iki kilidi sabit bir genel sıraya göre alır (eski sürümlerde bellek adresine, güncel sürümlerde CPU numarasına göre). Çizelgeleyicinin iki çalışma kuyruğunu birlikte kilitleyen double_rq_lock fonksiyonu buna örnektir." Another option is to name an example that still uses address order, such as `lock_two_nondirectories()` / inode ordering in the VFS.

### OS1-3. The mTHP size range is understated   [suspected] [low]
- **Location:** Bolum_08_Bellek_Yonetimi_Ders_Notu.html › 8.9.6 Büyük sayfalar › "Son sürümlerdeki mTHP ise 16–64 KiB'lık ara boyutlar kullanır." (HTML line ~1681)
- **Category:** misleading
- **Problem:** Multi-size THP (Linux 6.8+) allows every power-of-two order from 16 KiB up to just below the PMD size. With 4 KiB base pages on x86‑64 that is 16K, 32K, 64K, 128K, 256K, 512K and 1M, each enabled in its own `hugepages-<size>kB` sysfs directory. The 16–64 KiB sizes are common in practice (they match the arm64 contiguous-PTE sizes), but they are not the limit.
- **Evidence:** Kernel documentation `admin-guide/mm/transhuge.rst`, section "multi-size THP": it describes `/sys/kernel/mm/transparent_hugepage/hugepages-<size>kB/enabled` for each supported order (not fetched).
- **Reference:** Linux kernel docs, Documentation/admin-guide/mm/transhuge.rst — reference (not fetched).
- **Correction:** "Linux 6.8'den beri mTHP ise 4 KiB ile 2 MiB arasındaki ara boyutları (16 KiB, 32 KiB, 64 KiB … 1 MiB) kullanabilir."

### OS1-4. The quantum given with the Windows anti-starvation boost   [suspected] [low]
- **Location:** Bolum_05_CPU_Cizelgeleme_Ders_Notu.html › 5.8.5 Windows öncelikleri › "yaklaşık 4 saniye boyunca hazır olduğu hâlde çalışamamış iş parçacığının önceliği bir dilimlik süre için 15'e çıkarılır." (HTML line ~1869)
- **Category:** technical error (minor)
- **Problem:** Windows Internals describes the balance-set-manager boost as raising priority to 15 with a quantum target of 3 quantum units. On client Windows a normal quantum is 6 units (2 clock ticks), so the boost lasts about one clock tick, which is half a normal quantum. On server it is 1/12 of a quantum. "Bir dilimlik" therefore overstates the boosted run time.
- **Evidence:** Windows Internals, 7th ed., Part 1, Ch. 4, "Priority boosts for CPU starvation" — reference (not fetched).
- **Reference:** P. Yosifovich et al., *Windows Internals*, 7th ed., Part 1, Ch. 4.
- **Correction:** "…önceliği kısa bir süre için (3 dilim birimi, yani istemci sürümlerinde yaklaşık bir saat tıkı) 15'e çıkarılır."

---

Total: 4 (verified 1, suspected 3)

## OS2

Scope: `files/os/notlar/Bolum_09_Sanal_Bellek_Ders_Notu.html` … `Bolum_15_Linux_Ders_Notu.html` (7 files).

What I recomputed with Python (scripts in `scratchpad/os2/`), and found correct:
- **Ch. 9:** FIFO/LRU/OPT on the common string for 1–7 frames (all three curves). The Belady string (9 vs 10, and the set breaks at refs 7, 8, 11). The clock, NRU, enhanced-clock, aging (keyed) and WSClock traces. The LRU matrix, Tanenbaum aging, working-set sizes t=10…37 and the PFF trace. EAT tables, √(2se), TLB reach, the buddy traces and all "Kendini Dene" answers.
- **Ch. 10:** i-node location arithmetic, max-file sums, offset→block table, the FAT chains, the bitmap/list sizes and Tanenbaum's block-size table. The OSTEP I/O counts, the bread trace, the journal recovery trace and the exercises.
- **Ch. 11:** FCFS/SSTF/SCAN/C-SCAN/LOOK/C-LOOK on all four queues. PCIe rates, disk access times, RAID XOR examples, RAID performance and URE probability, the PIT divisors, the delta list and the ring buffer.
- **Ch. 12:** Amdahl, the omega routing and its conflicts, the directory example, the MESI and TTAS traces, topology diameters/links, e-cube routing and store-and-forward vs. cut-through. The 280-partition optimum (15) was rebuilt from the SVG edge list and confirmed. The 2-D page walk and the ticket-lock Java program (compiled and run with JDK 21, output 200000) were also checked.
- **Ch. 13:** toy RSA, DH/modpow tables, the SHA-256 digests (124 differing bits), the TOTP RFC 6238 values (287082 / 359152), brute-force times, the overflow byte counts and the covert-channel bits.
- **Ch. 14:** bisect sequences, KASAN shadow checks, lockdep cycles, bit-count/nibble tables, palette sizes, Amdahl and Brooks numbers.
- **Ch. 15:** page-walk indices for both addresses, nice weights, the EEVDF tables (Examples 15.4 and 15.5, re-simulated), the signal bitmasks, the SLUB free-list traces, the chmod/umask results and the /proc arithmetic.

---

### OS2-1. `stat` described as not following symbolic links   [verified] [medium]
- **Location:** Bolum_10_Dosya_Sistemleri › 10.3.5 Katı ve sembolik bağlar › Örnek 10.4 › "d/c: 1. Sembolik bağın kendi i-node'udur; stat bağı izlemediği için hedefin değil bağın sayısı gelir." (HTML line 678)
- **Category:** technical error
- **Problem:** The note introduces `stat` as a system call (10.2.4, "Bir programın öznitelikleri okuması stat sistem çağrısıyla olur"). The `stat()` system call *does* follow symbolic links. Called on `d/c`, which points to `a` in `d`, it reports i-node `d/a` with link count 2, not 1. Only `lstat()` reports the link itself. The coreutils `stat` command and `ls -l` happen to use `lstat`, but that is not what the sentence says. The same ambiguity recurs in exercise 2 ("p/h: 1 (sembolik bağın kendi i-node'u)"), which is fine for `ls -l`.
- **Evidence:** POSIX/Linux semantics: "stat() … retrieve information about the file pointed to by pathname … lstat() is identical to stat(), except that if pathname is a symbolic link, then it returns information about the link itself" (stat(2)).
- **Reference:** Linux man-pages stat(2); POSIX.1-2017 `lstat`.
- **Correction:** "d/c: 1. Sembolik bağın kendi i-node'udur; `lstat` (ve `ls -l`, `stat` komutu) bağı izlemediği için bağın sayısı gelir. `stat()` çağrısı ise bağı izler ve d/a'nın sayısını (2) verirdi."

### OS2-2. `/usr/bin/time -v ./prog | grep -i fault` filters nothing   [verified] [low]
- **Location:** Bolum_09_Sanal_Bellek › 9.2.6 Komutu yeniden başlatma ve hata türleri › "$ /usr/bin/time -v ./prog | grep -i fault" (HTML line 477)
- **Category:** code
- **Problem:** GNU `time` writes its report, including "Minor/Major page faults", to **stderr**. The pipe carries only the program's stdout, so `grep` never sees the fault lines. The full report still appears on the terminal, unfiltered.
- **Evidence:** GNU time manual: "time … writes a message to standard error giving timing statistics". `-o FILE` redirects it.
- **Reference:** GNU time(1) manual.
- **Correction:** `$ /usr/bin/time -v ./prog 2>&1 >/dev/null | grep -i fault`, or the shorter `/usr/bin/time -v ./prog 2>&1 | grep -i fault`.

### OS2-3. Kernel mutex spinning attributed to the futex-based mutex   [verified] [low]
- **Location:** Bolum_12_Cok_Islemcili_Sistemler › 12.4.5 Dönmek mi, geçiş yapmak mı? › "Linux'un futex tabanlı mutex'i, kilidin sahibi başka bir CPU'da çalışıyorsa kısa süre döner, sahip uyuyorsa hemen uyur." (HTML line 865)
- **Category:** misleading
- **Problem:** Two different locks are being conflated.
  - The owner-aware behaviour ("spin while the owner is running on another CPU, otherwise sleep") is the optimistic spinning of the **in-kernel** `struct mutex`, which is not futex-based.
  - The user-space futex-based mutex (glibc `pthread_mutex_t`) does not spin by default. Only the `PTHREAD_MUTEX_ADAPTIVE_NP` type spins, for a bounded count, and it has no knowledge of whether the owner is running.
- **Evidence:** The kernel docs describe mid-path optimistic spinning "while the lock owner is running". The glibc adaptive mutex uses a spin count, not an owner check.
- **Reference:** docs.kernel.org/locking/mutex-design.rst; glibc `nptl/pthread_mutex_lock.c` (PTHREAD_MUTEX_ADAPTIVE_NP).
- **Correction:** "Linux çekirdeğinin kendi mutex'i, kilidin sahibi başka bir CPU'da çalışıyorsa kısa süre döner (iyimser dönme), sahip uyuyorsa hemen uyur. Kullanıcı alanındaki futex tabanlı pthread mutex'i varsayılan olarak dönmez. Uyarlamalı türü (PTHREAD_MUTEX_ADAPTIVE_NP) sınırlı sayıda döner."

### OS2-4. Double-buffering time formula written as max(T, C)   [verified] [low]
- **Location:** Bolum_11_Giris_Cikis › 11.6.6 Ara belleğe alma › Örnek 11.7 › "Çift tampon. … C + M = 8 ≤ T olduğundan darboğaz aygıttır: max(T, C) = 10 ms." (HTML line 940)
- **Category:** math
- **Problem:** With double buffering the per-block time is max(T, C + M), not max(T, C). The copy M stays on the consumer side. The number (10 ms) is right only because C + M ≤ T, which the sentence itself uses. Written as max(T, C), the formula gives a wrong result whenever C < T < C + M (for example T = 7, C = 6, M = 2 gives 7 instead of 8).
- **Evidence:** Standard model (Stallings, *Operating Systems*, I/O buffering section): single buffer max(C, T) + M; double buffer max(C + M, T).
- **Reference:** W. Stallings, *Operating Systems: Internals and Design Principles*, §11.4 (reference, not fetched).
- **Correction:** "… darboğaz aygıttır: max(T, C + M) = max(10, 8) = 10 ms."

### OS2-5. glibc `fork` is not "a clone with only SIGCHLD"   [verified] [low]
- **Location:** Bolum_15_Linux › 15.4.4 clone() bayrakları ve NPTL › "glibc'de fork , yalnız SIGCHLD bayrağıyla çağrılan bir clone 'dur." (HTML line 570)
- **Category:** technical error
- **Problem:** glibc's `fork()` calls `clone(CLONE_CHILD_SETTID | CLONE_CHILD_CLEARTID | SIGCHLD, …)`. These two flags set and clear the child's TID word for the thread library. The conceptual point (no sharing flags) is right, but the "yalnız SIGCHLD" claim is not.
- **Evidence:** glibc `sysdeps/unix/sysv/linux/arch-fork.h`: `const int flags = CLONE_CHILD_SETTID | CLONE_CHILD_CLEARTID | SIGCHLD;`. The plain `fork` system call is equivalent to `clone(SIGCHLD)`.
- **Reference:** glibc source, arch-fork.h (reference, not fetched); clone(2).
- **Correction:** "glibc'de fork , paylaşım bayrağı içermeyen bir clone 'dur: CLONE_CHILD_SETTID | CLONE_CHILD_CLEARTID | SIGCHLD (çekirdeğin fork çağrısı clone(SIGCHLD) ile eşdeğerdir)."

### OS2-6. "2048 pointers = two indirect blocks" for the ext2 equivalent of an extent   [verified] [low]
- **Location:** Bolum_15_Linux › 15.10.5 ext2 ve ext4'ün disk düzeni › "Dolaylı bloklarla aynı bilgi 2048 işaretçi, iki dolaylı blok demekti." (HTML line 1226)
- **Category:** math
- **Problem:** With 12 direct pointers and 1024 pointers per block, a 2048-block file needs 3 index blocks, not 2: 12 direct, 1024 via the single-indirect block, and the remaining 1012 via the double-indirect block plus one second-level block. Ch. 10 does this calculation correctly for its 33,968-block example ("35 indis bloğu").
- **Evidence:** 2048 − 12 − 1024 = 1012 > 0, so the double-indirect level is needed (its root block plus ⌈1012/1024⌉ = 1 child block). Total index blocks: 1 + 1 + 1 = 3.
- **Reference:** ext2 i-node layout (12 direct, single, double, triple pointers).
- **Correction:** "Dolaylı bloklarla aynı bilgi 2048 işaretçi, yani tekli dolaylı blok, ikili dolaylı blok ve onun gösterdiği bir blok olmak üzere üç indis bloğu demekti."

### OS2-7. Thompson's Turing Award dated 1984   [verified] [low]
- **Location:** Bolum_13_Guvenlik › 13.7 İçeriden saldırılar › "Ken Thompson'ın 1984'teki Turing Ödülü konuşması" (HTML line 1624)
- **Category:** reference
- **Problem:** Thompson (with Ritchie) received the 1983 ACM Turing Award and gave the lecture in October 1983. "Reflections on Trusting Trust" was *published* in CACM 27(8), August 1984.
- **Evidence:** ACM Turing Award laureates list: Ken Thompson, 1983.
- **Reference:** amturing.acm.org (reference, not fetched); K. Thompson, "Reflections on Trusting Trust", CACM 27(8):761–763, 1984.
- **Correction:** "Ken Thompson'ın 1983 Turing Ödülü konuşması (CACM, 1984)".

### OS2-8. Browser revocation check described as OCSP/CRL   [suspected] [low]
- **Location:** Bolum_13_Guvenlik › 13.2.7 Sertifikalar ve açık anahtar altyapısı › "Sertifikanın geri alınıp alınmadığını (OCSP ya da CRL ile) … denetler." (HTML line 600; same in Şekil 13.12 "5. İptal (OCSP/CRL)")
- **Category:** outdated
- **Problem:** As of 2026, browsers do not do live per-connection OCSP or CRL fetching. They use pushed revocation sets (Chrome CRLSets, Firefox CRLite). OCSP has become optional in the CA/B Forum Baseline Requirements, and Let's Encrypt shut down its OCSP service in 2025. The sentence presents the older model as current.
- **Evidence:** CA/B Forum Ballot SC-063 made OCSP optional and CRLs mandatory. Let's Encrypt announced the end of OCSP (responders off in 2025). Chrome has used CRLSets since 2012.
- **Reference:** Let's Encrypt blog "Ending OCSP Support in 2025" (not fetched); Mozilla CRLite documentation (not fetched).
- **Correction:** "Sertifikanın geri alınıp alınmadığını tarayıcıya önceden dağıtılan iptal listeleriyle (CRLite, CRLSets; bunlar CA'ların CRL'lerinden üretilir) denetler. Eski OCSP sorgusu artık yaygın değildir."

### OS2-9. Free-list chart label 1.910.000 vs text 1.914.828   [verified] [low]
- **Location:** Bolum_10_Dosya_Sistemleri › 10.8.4 Sayısal karşılaştırma › Şekil 10.39 label "boş liste | 1.910.000" vs text "488.281.250 / 255 ≈ 1.914.828 blok" (HTML lines 1287 and 1290)
- **Category:** inconsistency
- **Problem:** The bar label shows a precise-looking value (1.910.000) that disagrees with the computed value in the text (1.914.828) and the table (≈ 1,91 milyon).
- **Evidence:** 488,281,250 / 255 = 1,914,828.4.
- **Reference:** —
- **Correction:** Label "1.914.828" (or "≈ 1,91 milyon").

### OS2-10. Windows memory-compression store placed in the System process   [suspected] [low]
- **Location:** Bolum_09_Sanal_Bellek › 9.13.3 Windows: çalışma kümeleri ve sıkıştırma › "kırpılan sayfalar sistem sürecindeki bir sıkıştırma deposunda tutulur" (HTML line 1967)
- **Category:** outdated
- **Problem:** That was the design in the first Windows 10 builds (2015). Since Windows 10 1607 the store lives in a separate minimal process called "Memory Compression", which Task Manager shows separately.
- **Evidence:** Windows Internals 7th ed., Part 1, ch. 5 (Memory compression) describes the Memory Compression process.
- **Reference:** Yosifovich et al., *Windows Internals*, 7th ed., Part 1, ch. 5 (reference, not fetched).
- **Correction:** "kırpılan sayfalar ayrı bir “Memory Compression” sürecindeki sıkıştırma deposunda tutulur (ilk Windows 10 sürümlerinde bu depo System sürecindeydi)".

### OS2-11. Tanenbaum figure numbers mixed between editions   [suspected] [low]
- **Location:** Bolum_09_Sanal_Bellek. The captions in question:
  - Şekil 9.30 "Tanenbaum Şekil 3-17" (HTML line 1245)
  - Şekil 9.33 "Şekil 3-20'nin yeniden çizimi" (line 1341)
  - Şekil 9.34 "Şekil 3-21" (line 1364)
  - Şekil 9.39 "Şekil 3-22" (line 1500)
- **Category:** reference
- **Problem:** The references list the 4th and 5th editions. In the 4th edition the LRU-matrix figure was dropped, so aging is Fig. 3-17, the working-set algorithm Fig. 3-19, WSClock Fig. 3-20 and local vs. global Fig. 3-22. The numbers 3-20 and 3-21 used for the working-set algorithm and WSClock match the 3rd-edition numbering (where aging was 3-18). Marked suspected: I could not open the books to confirm.
- **Evidence:** Shift of one figure caused by the 3rd-edition matrix figure (3-17), recalled from both editions; not fetched.
- **Reference:** Tanenbaum & Bos, *Modern Operating Systems*, 4th ed., §3.4 (reference, not fetched).
- **Correction:** Check against the cited edition. With the 4th edition: working-set algorithm "Şekil 3-19", WSClock "Şekil 3-20".

### OS2-12. "Tanenbaum örneği 500 GB, 1 KiB blok" belongs to the 3rd edition   [suspected] [low]
- **Location:** Bolum_10_Dosya_Sistemleri › 10.8.4 Sayısal karşılaştırma › Tablo 10.17 "Tanenbaum örneği | 500 GB, 1 KiB blok" (HTML lines 1278–1287)
- **Category:** reference
- **Problem:** The 500-GB example (488 M blocks, 1.9 M list blocks, ≈60 K bitmap blocks) is from the 3rd edition. In the 4th edition, which the references cite, the example is a 1-TB disk (≈1 billion blocks, ≈4 M list blocks, ≈130 K bitmap blocks). The arithmetic in the note is correct; only the attribution is off.
- **Evidence:** Recollection of 4th ed. §4.4.1 "Keeping Track of Free Blocks"; not fetched.
- **Reference:** Tanenbaum & Bos, *Modern Operating Systems*, 4th ed., §4.4.1 (reference, not fetched).
- **Correction:** Either label the column "Tanenbaum (3. baskı) örneği" or switch it to the 1-TB/1-KiB example: 2³⁰ blocks; list 2³⁰/255 ≈ 4,21 M blocks; bitmap 2³⁰/8192 = 131.072 blocks.

---

Total: 12 (verified 8, suspected 4)

---

# Şüpheli bulguların sonucu (2026-12-13)

Her bulgu birincil kaynakla karşılaştırıldı. JAVA1-10 daha önce düzeltilmişti (notun kendi içindeki çelişki).

| Sonuç | Bulgular |
|---|---|
| Doğrulandı, düzeltildi (19) | AGT2-6, AGT2-7, AGT2-8, AGT2-9; JAVA1-11, JAVA2-26 … JAVA2-31; OS1-2, OS1-3, OS2-8, OS2-10 (Windows 11 üzerinde doğrudan gözlem); COMP1-13, COMP1-14, COMP1-16; ALG-13 (+ Algoritmalar Önemli İsimler sayfalarındaki KMP tarihçesi) |
| Reddedildi, not doğru (3) | AGT1-4 (Schwalbe & Walker 2001), AGT2-10 (Handbook of COMSOC, böl. 13), COMP1-15 (Excel otomatik yenileme yalnız Insider) |
| Karara bağlanamadı (5) | OS1-4 (Windows Internals 7. bs., böl. 4), OS2-11 ve OS2-12 (Tanenbaum 4./5. bs. şekil numaraları ve §4.4.1 örneği), DS1-15 (Goodrich–Tamassia 6. bs. §7.2.2; ayrıca TR "bankacı yöntemi" / EN "accounting method" farkı), ALG-12 (Knuth TAOCP c. 3 §6.4 zincirleme formülü) |

Karara bağlanamayanlar basılı kaynağın ilgili sayfası görülünce kapanır.

**Güncelleme (2026-12-13):** OS2-11 ve OS2-12, Tanenbaum & Bos *Modern Operating Systems* 4. baskısının PDF'iyle doğrulandı ve düzeltildi: çalışma kümesi algoritması Şekil 3-19, WSClock Şekil 3-20 (s. 249, 251); 4. baskıdaki boş blok örneği 1 TB'lık disk (yaklaşık 1 milyar blok, liste ≈ 4 milyon, biteşlem ≈ 130.000 blok; s. 334). Notlarda 500 GB örneği "3. baskı" olarak etiketlendi ve 4. baskının sayıları eklendi.

**Güncelleme (2026-12-13):** OS1-4, *Windows Internals* 7. baskı, 1. kısım, s. 260 ("Priority boosts for CPU starvation") ile doğrulandı ve düzeltildi: balance-set manager önceliği 15'e çıkarır ve "quantum target"ı 3 dilim birimine ayarlar (istemcide yaklaşık bir saat tıkı, normal dilimin yarısı). Açık kalan: DS1-15, ALG-12.

**Güncelleme (2026-12-13, kitaplarla):**
- **ALG-12 doğrulandı ve düzeltildi.** Knuth, TAOCP c. 3, §6.4, Table 2 (ayrı zincirleme, b = 1): başarısız arama α = 0,5'te 1,1065, α = 0,9'da 1,307; yani ≈ α + e^(−α). Notlarda ve sunumlarda tablo 1,11 / 1,31 yapıldı, oran "27 kat" → "39 kat" (50,5 / 1,31).
- **DS1-15 doğrulandı ve düzeltildi.** Goodrich–Tamassia–Goldwasser, 6. bs., §7.2.3 (s. 284) yöntemi "accounting method / cyber-dollars" diye anlatır, "banker's" demez. Türkçe not ve iki sunum "muhasebe yöntemi / siber dolar" olarak düzeltildi; İngilizce not zaten doğruydu.

Açık şüpheli bulgu kalmadı.
