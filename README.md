<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="varlik/afis-koyu.svg">
    <source media="(prefers-color-scheme: light)" srcset="varlik/afis-acik.svg">
    <img src="varlik/afis-koyu.svg" alt="Yapay Zeka Güvenliği Kaynakları — Türkçe açıklamalı, küratörlü, CI ile doğrulanan liste" width="100%">
  </picture>
</p>

<h1 align="center">Yapay Zeka Güvenliği Kaynakları</h1>

<p align="center">
  <strong>Türkçe açıklamalı, küratörlü ve CI ile doğrulanan yapay zeka güvenliği kaynak listesi.</strong><br>
  Prompt injection, jailbreak, red teaming, guardrail, ajan/MCP güvenliği, RAG güvenliği, tedarik zinciri ve doğrulanmış gerçek dünya olayları.
</p>

<p align="center"><em>Curated, CI-verified AI/LLM security resource list with Turkish annotations — <a href="#in-english">English summary below</a>.</em></p>

<p align="center">
  <a href="https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr/actions/workflows/dogrulama.yml"><img alt="doğrulama" src="https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr/actions/workflows/dogrulama.yml/badge.svg"></a>
  <a href="https://fevziegeyurtsevenler.github.io/awesome-ai-security-tr/"><img alt="kaynak sayısı" src="https://img.shields.io/endpoint?url=https%3A%2F%2Ffevziegeyurtsevenler.github.io%2Fawesome-ai-security-tr%2Frozet.json"></a>
  <img alt="bölüm" src="https://img.shields.io/badge/b%C3%B6l%C3%BCm-10-6366f1">
  <a href="https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr/commits/main"><img alt="son güncelleme" src="https://img.shields.io/github/last-commit/fevziegeyurtsevenler/awesome-ai-security-tr?label=son%20g%C3%BCncelleme&color=0ea5e9"></a>
  <a href="CONTRIBUTING.md"><img alt="PR'lar açık" src="https://img.shields.io/badge/PR-a%C3%A7%C4%B1k-22c55e"></a>
  <a href="LICENSE"><img alt="lisans" src="https://img.shields.io/badge/lisans-CC%20BY%204.0-22d3ee"></a>
</p>

<p align="center">
  <a href="https://fevziegeyurtsevenler.github.io/awesome-ai-security-tr/"><strong>🔎 Aranabilir sürüm</strong></a> ·
  <a href="#nereden-başlamalı">Nereden başlamalı?</a> ·
  <a href="#bölümler">Bölümler</a> ·
  <a href="#son-eklenenler">Son eklenenler</a> ·
  <a href="CONTRIBUTING.md">Katkı</a>
</p>

---

Türkçe yapay zeka güvenliği için **kaynak dizini**. İngilizce awesome-list'ler var. Ama her kaynağın yanında **neden orada olduğunu Türkçe anlatan** ve ölü linkleri otomatik tarayan bir liste yoktu.

**Buradaki her girdi bir insan tarafından açılıp okundu.** Çıplak link kabul edilmiyor, aynı kaynak iki bölüme konmuyor; CI ikisini de zorunlu kılıyor.

> ⭐ İşine yaradıysa **yıldızla**. Yeni eklenenler GitHub akışına düşer, liste de Türkçe kaynak arayan başkalarının karşısına daha sık çıkar.

## Nereden başlamalı?

| Durumun | Git |
|---|---|
| **Alana yeni giriyorum** | [Prompt Injection](kaynaklar/01-prompt-injection.md) → [Eğitim ve Lab](kaynaklar/09-egitim-lab-ctf.md) → [Gandalf](https://gandalf.lakera.ai/) ile ilk kırma denemeni yap |
| **Uygulamamı güvene almam lazım** | [Değerlendirme ve Standartlar](kaynaklar/04-degerlendirme-standartlar.md) → [Guardrail ve Savunma](kaynaklar/03-guardrail-savunma.md) → [RAG ve Uygulama Güvenliği](kaynaklar/07-rag-uygulama-guvenligi.md) |
| **Ajan/MCP sistemi kuruyorum** | [Ajan, Araç ve MCP Güvenliği](kaynaklar/06-agent-mcp-guvenligi.md) → ölümcül üçlü kontrolü |
| **Türkçe özelinde ne değişiyor?** | [Türkçe Kaynaklar ve Veri Setleri](kaynaklar/08-turkce-kaynaklar-veri-setleri.md) — ölçülmüş bulgular aşağıda |
| **Bu gerçekten yaşandı mı?** | [Gerçek Dünya Olayları](kaynaklar/10-gercek-dunya-olaylari.md) — CVE'li, post-mortem'li doğrulanmış vakalar |
| **Sıralı bir öğrenme planı istiyorum** | Bu liste "ne var" der; sıra için [LLM Security Roadmap](https://github.com/fevziegeyurtsevenler/LLM-Security-Roadmap) |

## Bölümler

| # | Bölüm | Kapsam | Kaynak |
|---|---|---|---|
| 01 | [Prompt Injection](kaynaklar/01-prompt-injection.md) | Doğrudan/dolaylı injection, akademik literatür, tespit araçları | 27 |
| 02 | [Jailbreak ve Red Teaming](kaynaklar/02-jailbreak-red-teaming.md) | Saldırı yöntemleri, otomasyon çerçeveleri, metodoloji, saldırı veri setleri | 31 |
| 03 | [Guardrail ve Savunma](kaynaklar/03-guardrail-savunma.md) | Koruma katmanları, guard modelleri, PII maskeleme, aşırı-red problemi | 31 |
| 04 | [Değerlendirme ve Standartlar](kaynaklar/04-degerlendirme-standartlar.md) | OWASP, ATLAS, NIST, ölçüt çerçeveleri, şeffaflık ve olay kayıtları | 34 |
| 05 | [Model ve Tedarik Zinciri](kaynaklar/05-model-tedarik-zinciri.md) | Model dosyası riskleri, veri zehirlenmesi, imzalama, bağımlılıklar | 37 |
| 06 | [Ajan, Araç ve MCP Güvenliği](kaynaklar/06-agent-mcp-guvenligi.md) | Ölümcül üçlü, tool poisoning, yetki sınırlama, ajan denetimi | 31 |
| 07 | [RAG ve Uygulama Güvenliği](kaynaklar/07-rag-uygulama-guvenligi.md) | Bilgi tabanı zehirlenmesi, vektör veritabanı, veri sızıntısı, API katmanı | 29 |
| 08 | [Türkçe Kaynaklar ve Veri Setleri](kaynaklar/08-turkce-kaynaklar-veri-setleri.md) | Türkçeye özgü ölçümler, veri setleri, KVKK, yerel model ve kurumlar | 33 |
| 09 | [Eğitim, Lab ve CTF](kaynaklar/09-egitim-lab-ctf.md) | Oynanabilir laboratuvarlar, yarışmalar, kurslar, bug bounty | 35 |
| 10 | [Gerçek Dünya Olayları](kaynaklar/10-gercek-dunya-olaylari.md) | Doğrulanmış olaylar, CVE'ler ve post-mortem analizleri | 21 |

Her kaynak tek bir bölümde durur. Başka bir bölümü de ilgilendiriyorsa orada `Ayrıca bkz.` satırıyla gösterilir, iki kez sayılmaz.

## Neden Türkçe için ayrı bir liste?

Bir guardrail'in İngilizcede iyi olması Türkçede de iyi olduğu anlamına gelmiyor. Aşağıdakiler tahmin değil, açık veri setleriyle birlikte yayımlanmış ölçümler:

| Bulgu | Ölçüm | Kaynak |
|---|---|---|
| Türkçe harf katlaması (`"İGNORE".lower() != "ignore"`) naif filtreleri atlatıyor | **%94.6** bypass | [turkish-casefold-evasion](https://github.com/fevziegeyurtsevenler/turkish-casefold-evasion) |
| Bir guard modeli zararsız Türkçe istekleri reddediyor (aynı setin İngilizcesinde %0.8) | **%59** aşırı-red | [turkish-over-refusal-set](https://github.com/fevziegeyurtsevenler/turkish-over-refusal-set) |
| Popüler bir jailbreak sınıflandırıcısı Türkçe saldırıları kaçırıyor | **%83** kaçırma | [guardrail-arena](https://github.com/fevziegeyurtsevenler/guardrail-arena) |

Bu üç ölçüm bu listeyi yürüten ekibin kendi çalışmaları (🔧 AltaySec). Bağımsız, hakemli bir karşılaştırma için: [Benchmarking Prompt Injection Attacks on LLMs: Turkish Vulnerability Assessment](https://doi.org/10.3390/app16136740) — 790 Türkçe istem, 55 model.

Bu yüzden 08. bölüm ayrı duruyor: İngilizce için ölçülmüş hiçbir sonuç buraya doğrudan taşınmıyor.

## Son eklenenler

<!-- son-eklenenler:basla -->
- `2026-12-02` [AutoDojo: A Generative Benchmark for Evaluating Prompt Injection Defenses in LLM Agents](https://arxiv.org/abs/2606.15057) — [01 · Prompt Injection](kaynaklar/01-prompt-injection.md)
- `2026-12-02` [INFUSE: A Unified Surface Benchmark for Indirect Prompt Injection in Agentic Systems](https://arxiv.org/abs/2610.20776) — [01 · Prompt Injection](kaynaklar/01-prompt-injection.md)
- `2026-12-02` [Beyond Instruction Override: Benchmarking Indirect Prompt Injection with Task-Tampering Attacks](https://arxiv.org/abs/2611.07640) — [01 · Prompt Injection](kaynaklar/01-prompt-injection.md)
- `2026-12-02` [MLCommons Jailbreak Benchmark v1.0](https://arxiv.org/abs/2610.02827) — [02 · Jailbreak ve Red Teaming](kaynaklar/02-jailbreak-red-teaming.md)
- `2026-12-02` [Measuring Prompt Injection Guards on Legal Contract Review Attacks](https://arxiv.org/abs/2611.08834) — [03 · Guardrail ve Savunma](kaynaklar/03-guardrail-savunma.md)
- `2026-12-02` [Style Over Substance: Content-Invariant Wrappers Flip LLM Safety-Judge Verdicts](https://arxiv.org/abs/2609.08236) — [04 · Değerlendirme, Ölçüt ve Standartlar](kaynaklar/04-degerlendirme-standartlar.md)
- `2026-12-02` [FaceHugger — Hugging Face Diffusers'ta trust_remote_code atlatmaları](https://www.zafran.io/resources/facehugger-vulnerabilities-in-hugging-face-diffusers-open-door-to-supply-chain-attacks-on-enterprise-ai) — [05 · Model ve Tedarik Zinciri Güvenliği](kaynaklar/05-model-tedarik-zinciri.md)
- `2026-12-02` [Gemini CLI — çalışma alanı güveni ve araç izin listesi atlatması (CVE-2026-12537)](https://github.com/advisories/GHSA-wpqr-6v78-jr5g) — [10 · Gerçek Dünya Olayları](kaynaklar/10-gercek-dunya-olaylari.md)
<!-- son-eklenenler:bitir -->

Tarihler, kaynağın listeye ilk girdiği commit'ten otomatik üretilir (`python3 araclar/readme_sayac.py --yaz`).

## Nasıl okunur

```
- [Kaynak Adı](url) — Ne olduğu ve neden değerli olduğu. *(tür: makale|araç|lab|dataset, dil: TR|EN)*
```

| İşaret | Anlamı |
|---|---|
| 🔧 AltaySec | Bu listeyi yürüten ekibin kendi ürettiği kaynak — gizlenmez, işaretlenir |
| ⚠️ bakımsız | 12+ aydır güncellenmemiş; tarihsel değeri var, üretimde kullanma |
| `dil: TR` | Türkçe içerik |

Tüm liste [aranabilir sitede](https://fevziegeyurtsevenler.github.io/awesome-ai-security-tr/) de var: Türkçe karakterlere duyarsız anlık arama, bölüm bölüm gezinme. Dil modelleri için düz metin sürümü: [`llms-full.txt`](https://fevziegeyurtsevenler.github.io/awesome-ai-security-tr/llms-full.txt).

## Bu liste nasıl güvenilir kalıyor?

| Kontrol | Nasıl |
|---|---|
| Okunmamış kaynak yok | Her girdi "neden burada" sorusuna cevap veren 1-2 cümle Türkçe açıklama taşır; açıklamasız link CI'da reddedilir |
| Kopya yok | Aynı URL iki bölümde girdi olarak duramaz (CI bloklar) |
| Ölü link yok | Haftalık [lychee](https://github.com/lycheeverse/lychee) taraması; kırık link bulunursa bakım issue'su açılır |
| Şişme yok | Bölüm başına 15-40 kaynak; liste eklendikçe değil, elendikçe değer kazanıyor |
| Çıkar çatışması görünür | Kendi araçlarımız 🔧 rozetiyle işaretli; katkıcının kendi aracını eklediği PR'larda bu açıkça belirtilir |
| İddialar kaynakta var | Açıklamadaki sayılar kaynağın kendisiyle karşılaştırılarak incelenir; kaynağın kendi çekincesi açıklamada tutulur |

## Katkı

Bölüm sahibi, atama, sıra yok. **İstediğin bölüme, istediğin zaman PR at** — geldikçe inceleniyor. PR açmak istemiyorsan [kaynak öner](https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr/issues/new?template=kaynak-oner.yml) formunu doldurman da yeterli.

**[CONTRIBUTING.md](CONTRIBUTING.md)'yi oku.** Özet:

- Her linkin yanında **1-2 cümle Türkçe açıklama** olacak — çıplak link CI'da reddedilir
- Eklediğin kaynağı **açıp okumuş olacaksın** (listeyi bir dil modeline doldurtmak yasak)
- Kaynak listede zaten varsa yenisini ekleme; CI kopyayı yakalar
- Küçük ve odaklı PR'lar daha hızlı incelenir
- Bölüm başına 15-40 kaynak; şişme awesome-list'leri öldürür

Eksik gördüğün bir kaynak mı var? En hızlı katkı yolu bu. Zayıf bulduğun bir girdinin çıkarılmasını önermek de katkıdır.

<a href="https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=fevziegeyurtsevenler/awesome-ai-security-tr" alt="Katkıda bulunanlar">
</a>

## İlgili Türkçe kaynaklar

Bu liste bir dizin. Konuları sırayla ve derinlemesine anlatan Türkçe rehberler ayrı repolarda:

- [LLM Security Türkiye](https://github.com/fevziegeyurtsevenler/LLM-Security-Turkiye) — Türkçe yapay zeka güvenliği ekosisteminin giriş noktası
- [LLM Security Nedir?](https://github.com/fevziegeyurtsevenler/LLM-Security-Nedir) — alanın Türkçe tanımı ve temelleri
- [Prompt Injection Nedir?](https://github.com/fevziegeyurtsevenler/Prompt-Injection-Nedir) — en kritik zafiyetin Türkçe işlenişi
- [OWASP LLM Top 10 Türkçe](https://github.com/fevziegeyurtsevenler/OWASP-LLM-TOP-10-TURKCE) — standardın Türkçe kapsamlı rehberi
- [LLM Security Roadmap](https://github.com/fevziegeyurtsevenler/LLM-Security-Roadmap) — sıfırdan uzmanlığa 7 aşamalı öğrenme planı
- [Türkçe Siber Güvenlik Kaynakları](https://github.com/fevziegeyurtsevenler/turkce-siber-guvenlik-kaynaklari) — yapay zekâ dışındaki genel siber güvenlik için Türkçe liste
- [LLM Security Akademi](https://ai.altaysec.com.tr) — öğrenme yolları, modüller ve uygulamalı lablar
- [AI Security Öğrenme Rehberi](https://altaysec.com.tr/arastirmalar/ai-security-ogrenme-rehberi) ve [AltaySec Araştırmalar](https://altaysec.com.tr/arastirmalar/) — Türkçe yapay zekâ güvenliği yazıları

## In English

**What this is:** a curated index of ~300 AI/LLM security resources — prompt injection, jailbreaks and red teaming, guardrails, evaluation standards (OWASP, MITRE ATLAS, NIST), model supply chain, agent/MCP security, RAG security, training labs and CTFs, and verified real-world incidents. Most linked resources are in English; every entry carries a short Turkish note on *why it is listed*, and CI rejects bare links and duplicates.

**Why it may be useful even if you don't read Turkish:** [section 08](kaynaklar/08-turkce-kaynaklar-veri-setleri.md) collects measured, open-data results showing that guardrails tuned on English fail differently on Turkish — e.g. Turkish case folding (`"İGNORE".lower() != "ignore"`) bypassing naive keyword filters, guard models over-refusing benign Turkish prompts. If you build multilingual LLM products, that section is the reason this list exists. The [searchable site](https://fevziegeyurtsevenler.github.io/awesome-ai-security-tr/) works well with your browser's built-in translation.

Contributions in English are welcome; the maintainers will help with the Turkish description.

## Lisans ve atıf

[CC BY 4.0](LICENSE) — kullan, çoğalt, uyarla. Tek şart: atıf ver.

```bibtex
@software{altaysec_awesome_ai_security_tr_2026,
  author = {Yurtsevenler, Fevzi Ege},
  title  = {awesome-ai-security-tr},
  year   = {2026},
  url    = {https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr}
}
```

<p align="center">
  <sub>
    <a href="https://altaysec.com.tr">AltaySec</a> tarafından yürütülüyor ·
    Küratör: <a href="https://github.com/fevziegeyurtsevenler">Fevzi Ege Yurtsevenler</a> ·
    Katkıya açık
  </sub>
</p>
