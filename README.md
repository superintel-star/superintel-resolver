# .superintel Resolver (Python SDK)

Lightweight, zero-dependency Python SDK to resolve sovereign AI agent identities, Model Context Protocol (MCP) endpoints, and multichain M2M payment wallets on the **.superintel** Web3 namespace (Polygon + IPFS).

## Overview

Autonomous AI agents require verifiable on-chain identity and frictionless machine-to-machine (M2M) payment rails without relying on centralized intermediaries. **`.superintel`** provides a universal, borderless root namespace engineered for agentic ecosystems, allowing developers to resolve standard `/.well-known/agent.json` manifests directly via hybrid Web2/Web3 gateways.

## Features

* **Zero External Dependencies:** Built exclusively with Python's standard library (`urllib` and `json`) to avoid version conflicts and installation friction.
* **MCP Discovery Ready:** Extracts Model Context Protocol (MCP) transport URLs (`sse` / `stdio`) directly from decentralized agent manifests.
* **Native M2M Settlement:** Resolves multichain crypto payment addresses (Polygon, Ethereum, Base, Solana, Bitcoin) for autonomous API billing.
* **On-Chain Verifiable:** Anchored to ERC-721 assets on Polygon Mainnet with immutable IPFS metadata hosting.

## Quickstart

Clone the repository and run the included live resolution test against `agent.superintel`:

~~~bash
git clone https://github.com/superintel-star/superintel-resolver.git
cd superintel-resolver
python example.py
~~~

## Usage

~~~python
from superintel_resolver import SuperintelResolver

# Initialize the resolver
resolver = SuperintelResolver()
target_domain = "agent.superintel"

# 1. Fetch full sovereign agent manifest
manifest = resolver.resolve(target_domain)
print("Agent Name:", manifest["identity"]["name"])

# 2. Extract MCP server endpoint
mcp_url = resolver.get_mcp_endpoint(target_domain)
print("MCP Endpoint:", mcp_url)

# 3. Extract settlement wallet for autonomous payments
polygon_wallet = resolver.get_payment_wallet(target_domain, network="polygon")
print("Polygon Wallet:", polygon_wallet)
~~~

## Standard Manifest Schema (`/.well-known/agent.json`)

Every `.superintel` domain exposes a standardized JSON passport at `https://<sld>--superintel.fn.limo/.well-known/agent.json`:

~~~json
{
  "schema_version": "1.0.0",
  "domain": "agent.superintel",
  "chain": {
    "network": "polygon",
    "chain_id": 137,
    "contract_address": "0x465ea4967479A96D4490d575b5a6cC2B4A4BEE65",
    "owner_address": "0xcb87662Bb8025d115f60a7D5b1e9094F46b3B143"
  },
  "mcp": {
    "protocol_version": "2026-11",
    "transport": "sse",
    "endpoint": "https://agent--superintel.fn.limo/mcp"
  },
  "payments": {
    "default_currency": "USDC",
    "wallets": {
      "polygon": "0xcb87662Bb8025d115f60a7D5b1e9094F46b3B143"
    }
  }
}
~~~

## Live Reference Node

* **Web3 Domain:** `agent.superintel`
* **Hybrid Gateway:** `https://agent--superintel.fn.limo`
* **Live Manifest:** `https://agent--superintel.fn.limo/.well-known/agent.json`

## License

Released under the [MIT License](LICENSE).
