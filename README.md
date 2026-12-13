# .superintel Resolver

SDK ligero en Python sin dependencias externas para consultar identidades de agentes IA, rutas MCP y billeteras de pago en dominios **.superintel**.

## Características principales
- **Sin librerías externas:** usa únicamente módulos nativos de Python (`urllib` y `json`).
- **Descubrimiento MCP:** lee la URL de conexión del servidor desde el manifiesto del dominio.
- **Pagos M2M:** obtiene direcciones de cobro en redes como Polygon.

## Instalación y prueba
1. Clona el repositorio desde GitHub y entra en la carpeta del proyecto.
2. Ejecuta `python example.py` para probar la consulta contra `agent.superintel`.

## Uso en Python
```python
from superintel_resolver import SuperintelResolver

sdk = SuperintelResolver()
info = sdk.resolve("agent.superintel")
print(info["identity"]["name"], sdk.get_mcp_endpoint("agent.superintel"))
```

## Estructura del manifiesto (`/.well-known/agent.json`)
```json
{
  "schema_version": "1.0.0",
  "domain": "agent.superintel",
  "identity": { "name": "Superintel Core Agent" },
  "chain": { "network": "polygon", "chain_id": 137 },
  "mcp": { "transport": "sse", "endpoint": "https://fn.limo" },
  "payments": { "wallets": { "polygon": "0xcb87662Bb8025d115f60a7D5b1e9094F46b3B143" } }
}
```

## Nodo de referencia y licencia
- **Portal del nodo:** https://fn.limo
- **Manifiesto:** https://fn.limo
- **Licencia:** MIT
