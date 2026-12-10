# Query Tools MCP Server - TODO

Bu belge, `mcp-tools/query-tools` dizininde geliştirilecek Python tabanlı MCP (Model Context Protocol) sunucusunun detaylı geliştirme adımlarını içerir.

## Yapılacaklar Listesi

1. [ ] **Temel Proje Yapısı ve Giriş Noktası (Skeleton & Core)**
   1.1. [x] `pyproject.toml` veya `requirements.txt` bağımlılık yönetimi dosyası (`mcp` SDK vb.)
   1.2. [x] `main.py` Giriş Noktası ve Sunucu İskeleti
       1.2.1. [x] `FastMCP` (veya `Server`) tabanlı MCP sunucu instance'ının oluşturulması
       1.2.2. [x] Stdio transport üzerinden asenkron (`asyncio`) ana döngü / `run()` yapılandırması
       1.2.3. [x] Modüler proje dizin yapısının (`src/` veya benzeri paketleme) kurulması
   1.3. [ ] Konfigürasyon ve Loglama Altyapısı
       1.3.1. [ ] `logging` modülü ile stderr tabanlı loglama konfigürasyonu (stdio çakışmasını önlemek için stdout yerine stderr kullanımı)
       1.3.2. [ ] Çevresel değişkenler (`.env` veya `pydantic-settings`) ile konfigürasyon yönetimi altyapısı

2. [ ] **Test Aracı (Test Tool) ve Yetenekleri**
   2.1. [ ] Örnek Araçlar (Tools) Geliştirilmesi
       2.1.1. [ ] Sistem durumunu veya echo girdisini döndüren `ping` / `echo` aracı
       2.1.2. [ ] Temel veri sorgulama veya hesaplama simülasyonu yapan örnek sorgu aracı
   2.2. [ ] Şema ve Tip Güvenliği
       2.2.1. [ ] `pydantic` modelleri ile tool input/output validasyon şemalarının tanımlanması
       2.2.2. [ ] Python type hints (`mypy` uyumlu) eksiksiz uygulanması

3. [ ] **Hata Yönetimi, Kaynaklar (Resources) ve Standartlar**
   3.1. [ ] Hata Yönetimi ve İstisnalar
       3.1.1. [ ] MCP protocol exception handling ve standart error code yönetimi
       3.1.2. [ ] Kullanıcı dostu ve loglanan hata mesajları
   3.2. [ ] Kaynaklar (Resources) ve Prompt Tanımları
       3.2.1. [ ] Temel MCP Resource veya Prompt stub'larının eklenmesi

4. [ ] **Test ve Doğrulama (Validation)**
   4.1. [ ] Entegrasyon ve Fonksiyonel Testler
       4.1.1. [ ] MCP Client/Server simülasyonu veya `pytest` tabanlı test senaryoları
       4.1.2. [ ] Stdio transport üzerinden manuel veya otomatik testlerin gerçekleştirilmesi

5. [x] **Yeniden Kullanılabilir MCP Base Sınıfı (Reusable MCP Base Class)**
   5.1. [x] `BaseMCPServer` sınıfının tasarlanması ve geliştirilmesi (`base_server.py`)
   5.2. [x] Alt sınıflardan (subclassing) kolayca tool ve resource kaydedebilme mekanizması
   5.3. [x] `mcp-tools/mcp-tools-base` dizinine kopyalanması ve belgelendirilmesi
