import ipaddress
import json
import re
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

EVM_ADDRESS_RE = re.compile(r"^0x[a-fA-F0-9]{40}$")
MAX_MANIFEST_BYTES = 65536  # 64 KB max payload
FREENAME_POLYGON_CONTRACT = "0x465ea4967479A96D4490d575b5a6cC2B4A4BEE65"
DEFAULT_POLYGON_RPC = "https://polygon-rpc.com"


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise urllib.error.HTTPError(
            newurl, code, "Redirects are blocked for SSRF protection", headers, fp
        )


class SuperintelResolver:
    """Zero-dependency SDK with On-Chain Polygon ownership verification for .superintel."""

    def __init__(
        self,
        gateway: str = "fn.limo",
        rpc_url: str = DEFAULT_POLYGON_RPC,
        timeout: int = 10,
        max_bytes: int = MAX_MANIFEST_BYTES,
    ) -> None:
        self.gateway = gateway.strip(".")
        self.rpc_url = rpc_url
        self.timeout = timeout
        self.max_bytes = max_bytes
        self._cache: Dict[str, Dict[str, Any]] = {}
        self._opener = urllib.request.build_opener(_NoRedirectHandler)

    def _normalize_domain(self, domain: str) -> str:
        clean = domain.strip().lower()
        if clean.startswith("https://"):
            clean = clean[8:]
        elif clean.startswith("http://"):
            clean = clean[7:]
        return clean.rstrip("/")

    def _is_safe_https_url(self, url: str) -> bool:
        if not isinstance(url, str):
            return False
        parsed = urllib.parse.urlparse(url.strip())
        if parsed.scheme != "https" or not parsed.hostname:
            return False
        host = parsed.hostname.lower()
        if host in ("localhost", "127.0.0.1", "::1") or host.endswith(".local"):
            return False
        try:
            ip = ipaddress.ip_address(host)
            if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
                return False
        except ValueError:
            pass
        return True

    def verify_onchain_owner(
        self,
        token_id: str,
        expected_owner: str,
        contract: str = FREENAME_POLYGON_CONTRACT,
    ) -> bool:
        """Calls ERC-721 ownerOf(uint256) on Polygon RPC to verify authentic NFT ownership."""
        if not EVM_ADDRESS_RE.match(expected_owner) or not EVM_ADDRESS_RE.match(contract):
            return False
        try:
            tid_int = int(str(token_id).strip())
            if tid_int < 0:
                return False
        except ValueError:
            return False

        # ERC-721 ownerOf(uint256) selector: 0x6352211e + 32-byte hex tokenId
        call_data = "0x6352211e" + hex(tid_int)[2:].zfill(64)
        payload = json.dumps({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "eth_call",
            "params": [{"to": contract, "data": call_data}, "latest"],
        }).encode("utf-8")

        req = urllib.request.Request(
            self.rpc_url,
            data=payload,
            headers={"Content-Type": "application/json", "User-Agent": "SuperintelResolver/1.2"},
        )
        with self._opener.open(req, timeout=self.timeout) as resp:
            result = json.loads(resp.read(4096).decode("utf-8")).get("result", "")

        if not isinstance(result, str) or len(result) < 66:
            return False
        actual_owner = "0x" + result[-40:]
        return actual_owner.lower() == expected_owner.strip().lower()

    def clear_cache(self) -> None:
        self._cache.clear()

    def resolve(
        self,
        domain: str,
        use_cache: bool = True,
        verify_onchain: bool = False,
    ) -> Dict[str, Any]:
        """Fetches, validates, caches, and optionally verifies on-chain ownership."""
        clean = self._normalize_domain(domain)
        if not clean.endswith(".superintel") or len(clean.split(".")) != 2:
            raise ValueError(f"Invalid .superintel domain: {domain}")

        if use_cache and clean in self._cache and not verify_onchain:
            return self._cache[clean]

        slug = clean.replace(".", "--")
        url = f"https://{slug}.{self.gateway}/.well-known/agent.json"

        req = urllib.request.Request(
            url,
            headers={"User-Agent": "SuperintelResolver/1.2", "Accept": "application/json"},
        )
        with self._opener.open(req, timeout=self.timeout) as response:
            raw = response.read(self.max_bytes + 1)
            if len(raw) > self.max_bytes:
                raise ValueError(f"Manifest exceeds max size ({self.max_bytes} bytes)")
            data = json.loads(raw.decode("utf-8-sig"))

        if not isinstance(data, dict):
            raise ValueError("Invalid manifest format: expected JSON object")

        if verify_onchain:
            chain = data.get("chain", {})
            token_id = chain.get("token_id")
            owner = chain.get("owner_address")
            contract = chain.get("contract_address", FREENAME_POLYGON_CONTRACT)
            if not token_id or not owner or not self.verify_onchain_owner(token_id, owner, contract):
                raise PermissionError(f"On-chain ownership verification failed for {clean}")

        self._cache[clean] = data
        return data

    def get_mcp_endpoint(self, domain: str, verify_onchain: bool = False) -> Optional[str]:
        """Returns a validated HTTPS MCP server endpoint."""
        endpoint = self.resolve(domain, verify_onchain=verify_onchain).get("mcp", {}).get("endpoint")
        if isinstance(endpoint, str) and self._is_safe_https_url(endpoint):
            return endpoint.strip()
        return None

    def get_payment_wallet(
        self,
        domain: str,
        network: str = "polygon",
        verify_onchain: bool = True,
    ) -> Optional[str]:
        """Returns a validated 0x wallet, enforcing on-chain NFT ownership check by default."""
        data = self.resolve(domain, verify_onchain=verify_onchain)
        wallets = data.get("payments", {}).get("wallets", {})
        if not isinstance(wallets, dict):
            return None
        wallet = wallets.get(network.strip().lower())
        if isinstance(wallet, str) and EVM_ADDRESS_RE.match(wallet.strip()):
            return wallet.strip()
        return None
