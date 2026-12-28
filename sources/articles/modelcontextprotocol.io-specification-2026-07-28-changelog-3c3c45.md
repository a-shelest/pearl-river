---
id: web:modelcontextprotocol.io/specification/2026-07-28/changelog
url: https://modelcontextprotocol.io/specification/2026-07-28/changelog
published: "2026-07-28"
read: "2026-12-28"
depth: main
grade: C
topics: [tools-and-protocols]
---
# Model Context Protocol: key changes in 2026-07-28

## What the source says

- Lists what changed in the MCP version of 28 July 2026 since November 2025.
- Sessions and the opening handshake are gone. Every request carries its own version and abilities, so any copy of a server can answer it.
- Servers must offer a way to discover their abilities. Long tasks moved to an optional extension.
- Three features are now on their way out: Roots, Sampling and Logging. So is the older way for clients to register themselves. Anything marked this way stays for at least twelve months.
- Servers should list tools in a fixed order, which helps the model provider reuse cached text.

## What we conclude

Build new servers for this version. State that must last between calls goes into a handle that the server gives out as a normal argument.

## Limits

Official documentation: reliable for what the protocol says, not for how well products follow it.
