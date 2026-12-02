# Katkı Rehberi

Bu liste **kapsamlı olmaya değil, seçici olmaya** çalışır. Değer eklenen linkten değil, elenen linkten gelir.

Katkı için GitHub hesabı ve bir PR yeterli. Konu uzmanı olmak şart değil; **eklediğin kaynağı okumuş olmak** şart.

---

## 1. Kalite çıtası

### Çıplak link kabul edilmez

Her girdi 1-2 cümlelik Türkçe açıklama içerir ve "neden burada" sorusuna cevap verir. Bu kural CI'da otomatik denetlenir.

```markdown
- [Kaynak Adı](https://url) — Ne olduğu ve neden değerli olduğu. *(tür: makale | araç | lab | dataset | standart, dil: TR | EN)*
```

**İyi:**
```markdown
- [garak](https://github.com/NVIDIA/garak) — LLM'lere karşı otomatik zafiyet taraması yapan tarayıcı; probe/detector mimarisi sayesinde kendi saldırı sınıfınızı eklemek kolay, alanın fiili `nmap`'i. *(tür: araç, dil: EN)*
```

**Reddedilir:**
```markdown
- [garak](https://github.com/NVIDIA/garak) — LLM güvenlik aracı.
- [garak](https://github.com/NVIDIA/garak)
```

Fark şu: iyi açıklama okuyucunun **tıklayıp tıklamayacağına karar vermesini** sağlar. "LLM güvenlik aracı" hiçbir karar verdirmez.

### Kaynağı okumuş ol

Eklediğin her kaynağı açıp inceledin mi? Bu listenin tek gerçek değeri bu. Bir dil modeline liste doldurtmak, listeyi diğer yüz listeden ayırt edilemez hâle getirir — ve bu repo tam da o listelerden farklı olmak için var.

### Açıklama kısa olsun — bu bir dizin

Ölçüm (Ağustos 2026): o günkü 317 girdinin medyanı **303 karakter**, %95'i 506 karakterin altında. Bir girdi paragrafa dönüştüğünde tarama işlevini kaybediyor. CI 700 karakterin üstünde uyarı basar (bloklamaz).

Uzun bir kaynağı kısaltmanın yolu, sayıları atmak değil **en karar-verdirici olanı tutmak**: on rakamdan ikisi okuyucunun tıklama kararını değiştiriyorsa diğer sekizi makalede kalabilir. Kaynağın kendi çekincesi ise (ör. "tek modelle sınırlı", "benchmark'ın yarısı kendi bulgusu") her zaman tutulur — o çekince, üçüncü bir başarı oranından daha değerlidir.

### Bölüm başına 15-40 kaynak

Alt sınır ciddiyet, üst sınır seçicilik içindir. Bir bölüm 40'ı geçiyorsa ya bölünmeli ya da zayıf girdiler elenmeli.

### Ölü ve bakımsız kaynaklar

- 12+ aydır güncellenmemiş araç/proje: `⚠️ bakımsız` işareti alır veya listeden çıkarılır
- Erişilemeyen link: CI yakalar, düzeltilir veya çıkarılır
- Bu kural listenin kendisine de uygulanır

### Aynı kaynak iki kez girmez

Bir kaynak birden fazla bölümü ilgilendirebilir, ama girdi olarak **tek bir bölümde** durur. Diğer bölümde gerekirse şöyle bir satırla gösterilir (madde işareti olmadan, girdi sayılmaz):

```markdown
*Ayrıca bkz.:* [Gandalf](https://gandalf.lakera.ai/) — açıklamasıyla [09 · Eğitim, Lab ve CTF](09-egitim-lab-ctf.md) bölümünde.
```

CI aynı URL'nin ikinci kez girdi olarak eklenmesini bloklar. Eklemeden önce [aranabilir sitede](https://fevziegeyurtsevenler.github.io/awesome-ai-security-tr/) kaynağın zaten listede olup olmadığına bak.

### Kendi kaynağını ekliyorsan söyle

Kendi yazdığın aracı, makaleyi ya da çalıştığın kurumun kaynağını eklemek yasak değil. Ama PR açıklamasında bunu **açıkça belirt**. Kendi aracını eklerken çıta biraz daha yüksek: aracın ne yaptığını ve sınırlarını dürüstçe anlatan bir README, en az bir gerçek kullanım örneği ve listedeki benzer araçlardan ne farkı olduğu. Aynı anda onlarca listeye gönderilen toplu tanıtım PR'ları kapatılır.

### Araç girdileri için kullanım kanıtı

Yeni yayımlanmış bir araç, ne kadar iyi tasarlanmış olursa olsun, okuyucuya henüz "başkası bunu kullandı" bilgisini veremez. Bu yüzden `tür: araç` girdilerinde aşağıdakilerden **en az biri** aranır, PR açıklamasında bağlantısıyla gösterilir:

- Aracın yazarı dışındaki bir projede kullanılıyor (ör. başka bir reponun CI'ında koşuyor)
- Bağımsız bir yazıda, konuşmada ya da makalede anılmış
- Gerçek bir sistemde bulgu üretmiş ve bu kamuya açık (advisory, issue, rapor)
- Toplulukta kendiliğinden görünür bir benimsenme var (yıldız, fork, dış katkıcı)

Bu çıta henüz karşılanmıyorsa PR açık kalabilir; kanıt oluşunca haber vermen yeterli.

### AltaySec kaynakları işaretlenir

Bu listeyi yürüten ekibin ürettiği kaynaklar `🔧 AltaySec` rozetiyle gösterilir. Kendi araçlarımızı listelemek meşru; gizlemek değil. Rozet olmadan eklenen AltaySec kaynağı PR'da düzeltilir.

## 2. Neyi listelemeyiz

- Genel "yapay zekaya giriş" içerikleri — bu bir **güvenlik** listesi
- Ödeme duvarı arkasındaki içerik (erişilebilir bir özeti yoksa)
- Kendi iddiasını doğrulamayan tanıtım yazıları
- Bir insanın okumadığı, toplu üretilmiş girdiler

## 3. Bölümler

Bölüm sahibi veya atama yok. İstediğin bölüme katkı verebilirsin.

| Dosya | Bölüm |
|---|---|
| `kaynaklar/01-prompt-injection.md` | Prompt Injection |
| `kaynaklar/02-jailbreak-red-teaming.md` | Jailbreak ve Red Teaming |
| `kaynaklar/03-guardrail-savunma.md` | Guardrail ve Savunma |
| `kaynaklar/04-degerlendirme-standartlar.md` | Değerlendirme ve Standartlar |
| `kaynaklar/05-model-tedarik-zinciri.md` | Model ve Tedarik Zinciri |
| `kaynaklar/06-agent-mcp-guvenligi.md` | Ajan, Araç ve MCP Güvenliği |
| `kaynaklar/07-rag-uygulama-guvenligi.md` | RAG ve Uygulama Güvenliği |
| `kaynaklar/08-turkce-kaynaklar-veri-setleri.md` | Türkçe Kaynaklar ve Veri Setleri |
| `kaynaklar/09-egitim-lab-ctf.md` | Eğitim, Lab ve CTF |
| `kaynaklar/10-gercek-dunya-olaylari.md` | Gerçek Dünya Olayları |

Bir bölüm 15 kaynağın altındaysa orası doldurulmayı bekliyor demektir — en kolay başlangıç noktası.

## 4. PR süreci

1. **Fork'la, ekle, PR aç.** Ön izin, issue veya atama gerekmiyor. PR açmak istemiyorsan [kaynak öner](https://github.com/fevziegeyurtsevenler/awesome-ai-security-tr/issues/new?template=kaynak-oner.yml) formu da yeterli.
2. Küçük ve sık PR at. 40 linklik tek dev PR yerine 8'erli parçalar hem daha hızlı incelenir hem daha iyi incelenir.
3. **Biçim denetimi yeşil olmalı** — bloklayıcı olan tek kapı bu, ve yerelde `python3 araclar/bicim-denetle.py` ile aynısını koşturabilirsin.
4. Ölü link taraması PR'da **bloklamaz**, yalnızca uyarı basar; üçüncü parti siteler bot koruması yüzünden canlıyken de hata dönebildiği için yetkili koşu haftalık zamanlanmış olandır.
5. **README'deki sayılara dokunma.** Toplam kaynak rozeti site her yayımlandığında kendiliğinden güncellenir; bölüm tablosunu ve "Son eklenenler"i küratör merge sonrası `python3 araclar/readme_sayac.py --yaz` ile yeniler. Sayı değişikliği içeren PR'lar birbirleriyle çakışıyordu.
6. PR'lar geldikçe küratör tarafından incelenir; uygun olanlar merge edilir.

## 5. Yerelde kontrol

CI'ın çalıştırdığı biçim denetiminin tamamını tek komutla kendin koşturabilirsin:

```bash
python3 araclar/bicim-denetle.py
```

Denetlediği şeyler: girdi sözleşmesine uymayan satırlar (hangi sebeple uymadığını da söyler), ham URL'ler, başka bölümde zaten bulunan kaynaklar, site üretecine kayıtlı olmayan bölümler ve bölüm boyutu sınırları. README'deki bölüm sayıları dosyalarla uyuşmuyorsa uyarı basar (bloklamaz).

**Ayırıcı em dash olmalı.** En sık yapılan hata, `[Ad](url)` ile açıklama arasına normal tire (`-`) koymak. Sözleşme em dash (`—`) bekliyor; normal tire kullanılırsa girdi sitede ve aramada **hiç görünmez**. Kopyalanacak karakter: `—`

Denetleyici, girdi sözleşmesini site üretecinin okuduğu aynı dosyadan (`araclar/bicim.py`) alır. Yani buradan geçen her satır sitede de yayımlanır; "CI yeşildi ama sitede yok" durumu olamaz.

## 6. Yeni bölüm önerisi

Mevcut on bölüme sığmayan bir konu varsa önce issue aç. Yeni bölüm en az 15 nitelikli kaynak gerektirir — daha azı mevcut bir bölümün alt başlığı olarak durmalı.

Yeni bölüm eklerken **iki dosyaya dokunman gerekir**:

1. `kaynaklar/NN-kisa-ad.md` — bölümün kendisi (H1 başlık, `>` ile bir cümlelik özet, sonra `##` alt başlıklar)
2. `araclar/site-uret.py` içindeki `META` sözlüğü — bölümün kısa adı ve arama odaklı meta açıklaması

İkincisini atlarsan bölüm sitede **hiç yayımlanmaz**; üreteç onu sessizce atlar. CI bu durumu yakalar ve PR'ı kırmızıya çevirir.
