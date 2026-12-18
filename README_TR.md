# 🧰 Mini Life Tools With Vibecoding

> Ders çalışma, zaman yönetimi, spor takibi ve günlük üretkenlik için geliştirilen hafif, **yerel öncelikli (local-first)** masaüstü ve CLI araçlarının tek çatı altında toplandığı açık kaynak monorepo arşivi.

[🇬🇧 English](./README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Local-First](https://img.shields.io/badge/Data-100%25%20Local--First-brightgreen.svg)](#felsefe)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-orange.svg)](./CONTRIBUTING.md)

---

## 📦 Uygulama Kataloğu

**Durum İkonları:** `✅ Ready` (Hazır) · `🚧 In Progress` (Geliştiriliyor) · `📝 Planned` (Planlandı)

| Kategori | Araç | Açıklama | Teknoloji | Durum |
| :--- | :--- | :--- | :--- | :---: |
| [Ders & Öğrenme](./01-study-and-learning/) | [PDF Study Reader](./01-study-and-learning/pdf-study-reader/) | Vurgulama, ders notu ve Markdown dışa aktarma özellikli yerel masaüstü PDF okuyucu. | C# / WPF | 📝 Planned |
| [Üretkenlik & Zaman](./02-productivity-and-time/) | [Time Planner Desktop](./02-productivity-and-time/time-planner-desktop/) | Yerel SQLite destekli, EN/TR dil seçenekli çevrimdışı günlük zaman bloklama ve görev planlayıcı. | C# / WPF | 📝 Planned |
| [Sağlık & Fitness](./03-health-and-fitness/) | [Workout Log Tracker](./03-health-and-fitness/workout-log-tracker/) | Minimal, yerel öncelikli antrenman günlüğü ve gelişim takip aracı. | Python / CLI | 📝 Planned |
| [Günlük Araçlar](./04-daily-utilities/) | [Bulk File Renamer](./04-daily-utilities/bulk-file-renamer/) | Regex, numaralandırma ve güvenli önizleme (`--dry-run`) destekli toplu dosya yeniden adlandırıcı. | Python / CLI | 📝 Planned |
| [Geliştirici & Sistem](./05-dev-and-system-helpers/) | [Local Backup Sync](./05-dev-and-system-helpers/local-backup-sync/) | Doğrulama toplamı (checksum) kontrollü artımlı yerel klasör yedekleme ve eşitleme aracı. | Python / CLI | 📝 Planned |

---

## 🗂️ Klasör Yapısı

Her araç kendi izole klasöründe (`README.md`, `SPEC.md`, `src/`, `assets/`) yaşar; böylece C# / WPF, Python, C++ ve Web projeleri birbirini etkilemeden bir arada geliştirilebilir.

- [`01-study-and-learning/`](./01-study-and-learning/) — Ders çalışma, okuma, not alma ve öğrenme araçları.
- [`02-productivity-and-time/`](./02-productivity-and-time/) — Çevrimdışı zaman bloklama, rutin ve görev planlama araçları.
- [`03-health-and-fitness/`](./03-health-and-fitness/) — Kişisel antrenman günlüğü, alışkanlık ve sağlık takip araçları.
- [`04-daily-utilities/`](./04-daily-utilities/) — Tekrarlayan günlük bilgisayar işlerini hızlandıran pratik araçlar.
- [`05-dev-and-system-helpers/`](./05-dev-and-system-helpers/) — Yerel yedekleme, sistem bakımı ve geliştirici yardımcıları.
- [`_templates/tool-template/`](./_templates/tool-template/) — Yeni araç oluştururken kullanılan standart klasör şablonu.
- [`scripts/`](./scripts/) — Repo otomasyon script'leri (`create_tool.py` dahil).

---

## 🚀 Hızlı Başlangıç ve Tek Tıkla Kurulum (`.exe`)

Ekstra `.NET` veya Python kurmadan doğrudan çalıştırılabilen **tek dosya `.exe`** sürümü için Windows sürümünü seç:

<p align="left">
  <a href="https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases">
    <img src="https://img.shields.io/badge/Windows_11_i%C3%A7in_Kur-.exe_(Tek_T%C4%B1k)-0078D6?style=for-the-badge&logo=windows11&logoColor=white" alt="Windows 11 için Kur (.exe)" />
  </a>
  &nbsp;
  <a href="https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases">
    <img src="https://img.shields.io/badge/Windows_10_i%C3%A7in_Kur-.exe_(Tek_T%C4%B1k)-005A9E?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 10 için Kur (.exe)" />
  </a>
</p>

<!-- Release dosyaları yüklendiğinde yukarıdaki bağlantılar doğrudan .exe indirme linkleriyle güncellenebilir:
  Windows 11: https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases/download/time-planner-desktop%2Fv1.0.0/TimePlannerDesktop-win11-x64.exe
  Windows 10: https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases/download/time-planner-desktop%2Fv1.0.0/TimePlannerDesktop-win10-x64.exe
-->

**3 Adımda Zahmetsiz Kullanım:**
1. Yukarıdaki **Windows 11 için Kur** veya **Windows 10 için Kur** butonuna tıkla ve [**GitHub Releases**](https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases) sayfasından güncel `.exe` dosyasını indir.
2. İndirdiğin `.exe` dosyasına çift tıkla — ekstra kurulum veya yönetici izni gerekmeden hemen açılır.
3. *(Sadece ilk açılışta)* Açık kaynak imzasız `.exe` için Windows SmartScreen uyarısı çıkarsa **Ek bilgi → Yine de çalıştır** seçeneğine tıkla.

> **Sürüm Etiket Formatı:** Birden fazla araç aynı monorepo içinde yer aldığı için sürüm etiketleri `<arac-klasoru>/v<surum>` formatını kullanır (ör. `time-planner-desktop/v1.0.0`).

### Kaynak Koddan Çalıştırma
1. Repoyu klonlayın:
   ```bash
   git clone https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding.git
   cd Mini-Life-Tools-With-Vibecoding
   ```
2. Çalıştırmak istediğiniz aracın klasörüne girip kendi `README.md` adımlarını izleyin.

---

## 🛠️ Yeni Araç Ekleme

Harici paket gerektirmeyen Python script'i ile `_templates/tool-template/` şablonundan saniyeler içinde yeni araç iskeleti oluşturabilirsiniz:

```bash
# Etkileşimli mod
python scripts/create_tool.py

# Dosya oluşturmadan önizleme (--dry-run)
python scripts/create_tool.py --category 4 --name "Hızlı Not CLI" --description "Terminal için hızlı not defteri." --stack "Python / CLI" --dry-run
```

Script, Türkçe karakterleri de destekleyerek otomatik `kebab-case` klasör adı üretir, hem `README.md` hem `SPEC.md` içindeki yer tutucuları doldurur ve ana/kategori katalog tablolarına ekleyebileceğiniz hazır Markdown satırlarını terminale yazdırır.

---

## 🔒 Felsefe

- **%100 Yerel Öncelikli (Local-First):** Notlarınız, planlarınız ve kayıtlarınız yalnızca kendi bilgisayarınızda tutulur (SQLite / JSON / düz metin).
- **Git'te Kullanıcı Verisi Yok:** Veritabanları (`*.db`, `*.sqlite*`), yerel ayarlar (`config.json`) ve gizli anahtarlar (`.env`) kök [`.gitignore`](./.gitignore) ile korunur.
- **Temiz İzolasyon:** Her mini araç kendi içinde bağımsız olarak geliştirilebilir, derlenebilir ve yayınlanabilir.

---

## 🤝 Katkıda Bulunma ve Lisans

Katkılar, hata bildirimleri ve yeni araç fikirleri her zaman memnuniyetle karşılanır! Pull Request açmadan önce [CONTRIBUTING.md](./CONTRIBUTING.md) dosyasını inceleyebilirsiniz.

[MIT Lisansı](./LICENSE) ile lisanslanmıştır.
