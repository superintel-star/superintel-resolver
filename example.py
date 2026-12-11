from superintel_resolver import SuperintelResolver

resolver = SuperintelResolver()
target = "agent.superintel"

data = resolver.resolve(target)
print("Agente       :", data["identity"]["name"])
print("Contrato     :", data["chain"]["contract_address"])
print("MCP Endpoint :", resolver.get_mcp_endpoint(target))
print("Wallet M2M   :", resolver.get_payment_wallet(target, "polygon"))
