# .superintel Resolver

Lightweight Python 3.8+ SDK with zero external dependencies and live Polygon ERC-721 ownership verification for querying AI agent profiles, MCP endpoints, and M2M payment wallets across **.superintel** domains.

## Core Capabilities
- **Standard Library Only:** Uses native `urllib`, `json`, `re`, and `ipaddress` modules without third-party packages.
- **On-Chain Ownership Verification:** Validates `ownerOf(tokenId)` directly against the Freename FNS contract on Polygon Mainnet before authorizing payment wallets.
- **Security Hardened:** Blocks HTTP redirects, prevents local/private SSRF, enforces HTTPS MCP endpoints, validates `0x` EVM addresses, and caps manifest downloads at 64 KB.
- **In-Memory Caching:** Avoids redundant gateway requests when reading multiple fields from the same domain.

## Quickstart
1. Clone the repository: `git clone https://github.com/superintel-star/superintel-resolver.git`
2. Enter the directory and run `python example.py` to test live resolution and Polygon verification against `agent.superintel`.

## Python Example
```python
from superintel_resolver import SuperintelResolver

sdk = SuperintelResolver()
profile = sdk.resolve("agent.superintel", verify_onchain=True)
print(profile.get("identity", {}).get("name"), sdk.get_mcp_endpoint("agent.superintel"))
```

## Manifest Schema (`/.well-known/agent.json`)
```json
{
  "schema_version": "1.2.0",
  "domain": "agent.superintel",
  "identity": { "name": "Superintel Core Agent" },
  "chain": {
    "network": "polygon",
    "chain_id": 137,
    "contract_address": "0x465ea4967479A96D4490d575b5a6cC2B4A4BEE65",
    "token_id": "64018777289881998654393568061902554556557035424468835447923871166740925372315",
    "owner_address": "0xcb87662Bb8025d115f60a7D5b1e9094F46b3B143"
  },
  "mcp": {
    "transport": "sse",
    "endpoint": "https://agent--superintel.fn.limo/mcp/manifest.json"
  },
  "payments": {
    "wallets": {
      "polygon": "0xcb87662Bb8025d115f60a7D5b1e9094F46b3B143"
    }
  }
}
```

## Live Node & License
- **Node Gateway:** https://agent--superintel.fn.limo
- **Agent Manifest:** https://agent--superintel.fn.limo/.well-known/agent.json
- **License:** MIT
