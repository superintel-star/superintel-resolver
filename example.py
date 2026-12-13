from superintel_resolver import SuperintelResolver

def main() -> None:
    resolver = SuperintelResolver()
    target = "agent.superintel"

    data = resolver.resolve(target)
    identity_name = data.get("identity", {}).get("name", target)
    contract = data.get("chain", {}).get("contract_address", "Not declared")
    mcp_url = resolver.get_mcp_endpoint(target)
    wallet = resolver.get_payment_wallet(target, "polygon", verify_onchain=False)

    print(f"Agent          : {identity_name}")
    print(f"FNS Contract   : {contract}")
    print(f"MCP Endpoint   : {mcp_url}")
    print(f"Payment Wallet : {wallet}")

if __name__ == "__main__":
    main()
