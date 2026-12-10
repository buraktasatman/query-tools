# Query Tools MCP Server - TODO

Bu belge, `mcp-tools/query-tools` dizininde geliştirilecek Python tabanlı MCP (Model Context Protocol) sunucusunun temel iskeletini ve geliştirme adımlarını içerir.

## Yapılacaklar Listesi

- [ ] **Temel Proje Yapısı (Skeleton)**
  - [ ] `pyproject.toml` veya `requirements.txt` bağımlılık yönetimi dosyası (`mcp` SDK vb.)
  - [ ] `main.py` veya giriş noktası (stdio transport ile çalışan temel MCP server yapısı)
  - [ ] Konfigürasyon ve loglama altyapısı

- [ ] **Test Aracı (Test Tool)**
  - [ ] MCP sunucusunun düzgün çalıştığını ve haberleştiğini doğrulamak için örnek bir `test_tool` veya `ping`/`echo` aracı geliştirilmesi
  - [ ] Test aracı için input/output şemaları ve tip güvenliği (Python type hints)

- [ ] **Hata Yönetimi ve Standartlar**
  - [ ] MCP standartlarına uygun hata yakalama ve anlamlı hata mesajları döndürme
  - [ ] Kod kalitesi ve tip kontrolü hazırlıkları

- [ ] **Test ve Doğrulama**
  - [ ] Geliştirilen sunucu ve test tool'unun stdio üzerinden manuel / otomatik test edilmesi
