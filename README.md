# .superintel Resolver

Zero-dependency Python SDK for querying AI agent profiles, MCP endpoints, and payment wallets across **.superintel** domains.

## Core Capabilities
- **Standard Library Only:** Uses native `urllib` and `json` modules without external packages.
- **MCP Endpoint Discovery:** Fetches active server transport URLs from domain metadata.
- **M2M Payment Routing:** Resolves settlement wallet addresses across supported blockchains.

## Quickstart
1. Clone your [superintel-resolver repository](https://github.com) and open its folder.
2. Run `python example.py` to test live resolution against `agent.superintel`.

## Python Example
```python
from superintel_resolver import SuperintelResolver

sdk = SuperintelResolver()
profile = sdk.resolve("agent.superintel")
print(profile["identity"]["name"], sdk.get_mcp_endpoint("agent.superintel"))
```

## Manifest Schema (`/.well-known/agent.json`)
```json
{
  "schema_version": "1.0.0",
  "domain": "agent.superintel",
  "identity": { "name": "Superintel Core Agent" },
  "mcp": { "transport": "sse", "endpoint": "https://agent--superintel . fn . limo/mcp" },
  "payments": { "wallets": { "polygon": "0xcb87662Bb8025d115f60a7D5b1e9094F46b3B143" } }
}
```

## Live Node & License
- **Node Gateway:** https://agent--superintel.fn.limo
- **Agent Manifest:** https://agent--superintel.fn.limo/.well-known/agent.json
- **License:** MIT
