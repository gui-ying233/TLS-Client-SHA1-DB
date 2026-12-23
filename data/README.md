# TLS 客户端指纹覆盖范围

59 个目标共 **226,479 个 Case**，全部已有观测。每个目标在配置的版本范围内组合运行时与客户端，并覆盖客户端默认行为和显式 `verify=False`。[常规目标配置](../config.json)

| 生态                        | 主要覆盖范围                                                                                                                              |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Node.js、Bun、Deno          | Node.js 20–26 的原生 HTTPS、fetch、JS 和 TS，以及 tsx、Oxc、Undici 和 Axios。Bun 1.2–1.5、Deno 2.0–2.9 的 JS 和 TS 入口。                 |
| Python                      | CPython 3.8–3.15 的可用版本，覆盖 urllib、Requests、urllib3、HTTPX、aiohttp、PycURL、Tornado 和 Scrapy。                                  |
| Go                          | Go 1.22–1.27 的标准库 `net/http`，以及 Resty、Colly、fasthttp 等客户端各自支持的版本组合。                                                |
| Lua 生态                    | Lua 5.1–5.5 和 LuaJIT 2.0/2.1 下的 LuaSec、lua-http，以及 OpenResty 下的 lua-resty-http，按 LuaRocks 的发行修订采集。                     |
| Java、.NET、PHP、Ruby、Rust | Java 11/17/21/25 和 .NET 8/9/10 的原生及第三方客户端，PHP 8.1–8.5、Ruby 3.2–4.0 的配置客户端，以及 Rust 的 Reqwest native-tls 和 rustls。 |
| 其他客户端                  | Ubuntu 系统 curl、wget、OpenSSL，C 的 libcurl、C++ 的 Boost.Beast，以及 Dart、Erlang 和 Perl 客户端。                                     |

另外，GitHub Actions 的 15 个环境目标共 **30 个 Case** 已覆盖，涵盖 Debian 13、Ubuntu 26.04、Alpine 3.22 和 macOS 15/26 各自配置的客户端。[环境目标配置](../config.environments.json)

宿主机上的覆盖率脚本使用较宽的 setup-python 版本清单。该清单中仍有 **1,254 个**位于 Docker 的 uv 可用版本范围之外的 Python Case 尚无观测。[覆盖率脚本](../scripts/coverage.py)
