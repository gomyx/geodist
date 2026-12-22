# geodist

Great-circle distance MCP server: haversine distance, initial bearing and midpoint between latitude and longitude pairs.

Experimental Model Context Protocol server for travel and logistics questions. Distances are computed on a spherical Earth (mean radius 6371.0088 km), which is within about 0.5% of the ellipsoid for most routes.

Status: experimental, a small learning project. Tool names and outputs may change.

## Tools

- `distance`: Haversine distance between two points; unit km, mi or nmi.
- `bearing`: Initial compass bearing in degrees from point 1 to point 2.
- `midpoint`: Point halfway along the great circle, as [lat, lon].

## Run

```
uvx --from git+https://github.com/gomyx/geodist geodist
```

Client config (Claude Desktop, Cursor, or any MCP client that launches stdio servers):

```json
{"mcpServers": {"geodist": {"command": "uvx", "args": ["--from", "git+https://github.com/gomyx/geodist", "geodist"]}}}
```

## Develop

```
python tests/test_core.py
```

The core functions have no MCP dependency, so the tests run with the standard library only.

## License

MIT
