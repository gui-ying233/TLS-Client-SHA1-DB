# TLS-Client-SHA1-DB

基于 Cloudflare TLS 客户端 SHA-1 指纹算法的数据库，通过实际 TLS 握手采集不同语言、HTTP 客户端、运行时版本及系统环境的 ClientHello 指纹，可用于匹配 Cloudflare Workers 的 [`request.cf`](https://developers.cloudflare.com/workers/runtime-apis/request/#incomingrequestcfproperties) 和 Ruleset Engine 中的相应字段。

## 指纹索引

[**浏览全部索引**](data/index/)

| Cloudflare Workers | Cloudflare Ruleset Engine | 索引 |
| --- | --- | --- |
| `tlsClientCiphersSha1` | [`cf.tls_client_ciphers_sha1`](https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/cf.tls_client_ciphers_sha1/) | [JSON](data/index/tlsClientCiphersSha1/) |
| `tlsClientExtensionsSha1` | [`cf.tls_client_extensions_sha1`](https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/cf.tls_client_extensions_sha1/) | [JSON](data/index/tlsClientExtensionsSha1/) |
| `tlsClientExtensionsSha1Le` | [`cf.tls_client_extensions_sha1_le`](https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/cf.tls_client_extensions_sha1_le/) | [JSON](data/index/tlsClientExtensionsSha1Le/) |

索引路径为 `data/index/<字段>/<Base64 SHA-1>.json`，文件名中的 `/` 替换为 `_`，保留 `+` 和 `=`。

每个 JSON 文件列出对应的语言、客户端及同次握手中观测到的其他指纹。

[覆盖范围与研究](data/README.md)
