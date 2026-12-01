from fastmcp import FastMCP
mcp = FastMCP('AUTOCOR')
DEVICES = {'R1': {'loopback':'10.255.0.1'}, 'R2': {'loopback':'10.255.0.2'}}
@mcp.tool
def get_device(hostname: str) -> dict:
    """Get approved inventory information; read only."""
    if hostname not in DEVICES: raise ValueError('Unknown device')
    return DEVICES[hostname]
if __name__ == '__main__': mcp.run()
