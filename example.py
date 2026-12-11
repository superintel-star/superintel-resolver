from superintel_resolver import SuperintelResolver

resolver = SuperintelResolver()
target = "agent.superintel"

data = resolver.resolve(target)
print("Agent        :", data["identity"]["name"])
print("Contract     :", data["chain"]["contract_address"])
print("MCP Endpoint :", resolver.get_mcp_endpoint(target))
print("M2M Wallet   :", resolver.get_payment_wallet(target, "polygon"))
