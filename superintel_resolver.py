import json
import urllib.request
from typing import Dict, Any, Optional

class SuperintelResolver:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def _to_gateway_url(self, domain: str) -> str:
        clean_domain = domain.strip().lower()
        if not clean_domain.endswith(".superintel"):
            raise ValueError(f"El dominio '{domain}' debe terminar en .superintel")
        sld = clean_domain.removesuffix(".superintel")
        return f"https://{sld}--superintel.fn.limo"

    def resolve(self, domain: str) -> Dict[str, Any]:
        base_url = self._to_gateway_url(domain)
        manifest_url = f"{base_url}/.well-known/agent.json"
        req = urllib.request.Request(manifest_url, headers={"User-Agent": "SuperintelResolver/1.0"})
        with urllib.request.urlopen(req, timeout=self.timeout) as response:
            return json.loads(response.read().decode("utf-8-sig"))

    def get_mcp_endpoint(self, domain: str) -> Optional[str]:
        return self.resolve(domain).get("mcp", {}).get("endpoint")

    def get_payment_wallet(self, domain: str, network: str = "polygon") -> Optional[str]:
        wallets = self.resolve(domain).get("payments", {}).get("wallets", {})
        return wallets.get(network.lower())
