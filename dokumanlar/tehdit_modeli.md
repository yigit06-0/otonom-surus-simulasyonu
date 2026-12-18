# Tehdit Modeli — Otonom Sürüş Simülasyonu

**Hazırlayan:** Mustafa Emre Aydın (C - Komut Yolu: Güvenlik & Yer İstasyonu)
**Tarih:** 19 Aralık 2026
**Sürüm:** 1.0 (Hafta 1 Taslağı)
**Kapsam:** Komut yolu (`arayuz/komut` → `guvenlik/onayli_komut`) ve ZeroMQ mesajlaşma katmanı (`veriyolu.py`)

---

## 1. Amaç ve Korunan Varlıklar

Bu doküman, otonom sürüş simülasyonunun **komut doğrulama**, **yetkilendirme** ve **denetim izi** katmanına yönelik temel tehditleri, alınacak önlemleri ve 6. haftada yapılacak saldırı testi senaryolarını tanımlar.

**Korunan temel varlıklar:**
- Araç kontrol komutları (`baslat`, `dur`, `hiz_degistir`)
- Komut bütünlüğü ve kaynağı (`imza`, `rol`)
- Komut sırası ve güncelliği (`komut_no`, `kare_zamani`)
- Denetim izi (audit log) kayıtları

---

## 2. Güvenlik Sınırları ve Varsayımlar

- Sistem yerel ortamda (`127.0.0.1`) ZeroMQ PUB/SUB portları (`5551–5555`) üzerinden çalışır.
- Kontrolcü **yalnızca** `guvenlik/onayli_komut` (port `5555`) konusunu dinler; `arayuz/komut` (port `5554`) mesajlarını doğrudan kabul etmez.
- Gerçek donanım, güvenli önyükleme (secure boot), firmware imzalama ve fiziksel CAN bus güvenliği bu projenin **kapsamı dışındadır**.

---

## 3. Tehditler ve Önlemler (STRIDE Özeti)

| ID | Tehdit | Kategori | Etki | Alınacak Önlem | Hedef Hafta |
|----|--------|----------|------|----------------|-------------|
| **T1** | **Sahte komut gönderimi (Spoofing):** Bir sürecin veya saldırganın `operator` gibi davranıp `arayuz/komut` yayınlaması | Spoofing | Yüksek | Komutların paylaşılan gizli anahtar ile **HMAC-SHA256** imzalanması ve güvenlik katmanında doğrulanması | Hafta 2–3 |
| **T2** | **Komut değiştirme (Tampering):** İletim sırasında `tip` veya `deger` alanının değiştirilmesi (örn. hızın aşırı artırılması) | Tampering | Yüksek | `tip`, `deger`, `rol`, `komut_no` alanlarının imzaya dahil edilmesi; `deger` için mantıklı alt/üst sınır kontrolü | Hafta 2–3 |
| **T3** | **Tekrarlama saldırısı (Replay Attack):** Daha önce geçerli olan bir komutun kaydedilip tekrar gönderilmesi | Repudiation / Elevation | Orta | Her komutta 1 artan `komut_no` kontrolü (`komut_no <= son_komut_no` ise reddet) ve zaman damgası kontrolü | Hafta 2–3 |
| **T4** | **Yetkisiz işlem (Elevation of Privilege):** `gozlemci` rolündeki bir kullanıcının `baslat`, `dur` veya `hiz_degistir` göndermesi | Elevation of Privilege | Yüksek | Rol Tabanlı Erişim Kontrolü (RBAC): sadece `operator` rolü komut gönderebilir; diğer tüm roller reddedilir | Hafta 4 |
| **T5** | **İnkâr etme / İz kaybı (Repudiation):** Reddedilen veya onaylanan bir komutun kim tarafından ne zaman gönderildiğinin bilinmemesi | Repudiation | Orta | Tüm onaylanan ve reddedilen komutların *zaman, rol, komut_no, tip, deger, sonuç, ret sebebi* ile denetim izine yazılması ve panelde gösterilmesi | Hafta 5–6 |
| **T6** | **Güvenlik katmanını atlama (Bypass):** Kontrolcünün doğrudan `arayuz/komut` konusunu dinlemesi | Tampering / Elevation | Yüksek | Mimari kural: kontrolcü yalnızca `guvenlik/onayli_komut` konusunu dinler; kod gözden geçirmede (PR) doğrulanır | Hafta 1 (Sürekli) |

---

## 4. Planlanan Saldırı Testleri (Hafta 6)

Ölçüm aşamasında aşağıdaki senaryolar otomatik bir test betiğiyle çalıştırılıp sonuçlar raporlanacaktır:

1. **İmzasız / bozuk imzalı komut testi** → Beklenen: `%100 reddedildi`
2. **İletimde `deger` alanı değiştirilmiş komut testi** → Beklenen: `%100 reddedildi`
3. **Eski `komut_no` ile replay saldırısı testi** → Beklenen: `%100 reddedildi`
4. **`gozlemci` rolüyle `baslat` ve `hiz_degistir` denemesi** → Beklenen: `%100 engellendi`
5. **Denetim izi doğrulaması** → Beklenen: Reddedilen ve onaylanan her deneme logda eksiksiz görünür

---

## 5. Başarı Ölçütleri

| Ölçüt | Hedef |
|-------|-------|
| Reddedilmesi gereken komutların reddedilme oranı | `%100` |
| Yetkisiz rol denemelerinin engellenme oranı | `%100` |
| Denetim izine düşme oranı | `%100` |