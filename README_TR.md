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
| [Üretkenlik & Zaman](./02-productivity-and-time/) | [Time Planner Desktop](./02-productivity-and-time/time-planner-desktop/) | Yerel SQLite destekli çevrimdışı günlük zaman bloklama ve görev planlayıcı. | C# / WPF | 📝 Planned |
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

## 🚀 Hızlı Başlangıç ve Sürümler (Releases)

### Derlemeden Hazır İndir
Bir araç `✅ Ready` durumuna ulaştığında, doğrudan çalıştırılabilir `.exe` / `.zip` paketleri [**GitHub Releases**](https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases) sayfasında yayınlanır.

Birden fazla araç aynı monorepo içinde yer aldığı için sürüm etiketleri `<arac-klasoru>/v<surum>` formatını kullanır (ör. `pdf-study-reader/v0.1.0`).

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
