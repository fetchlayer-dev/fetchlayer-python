# FetchLayer Python SDK

[![PyPI](https://img.shields.io/pypi/v/fetchlayer.svg)](https://pypi.org/project/fetchlayer/)
[![Python versions](https://img.shields.io/pypi/pyversions/fetchlayer.svg)](https://pypi.org/project/fetchlayer/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/LICENSE)
[![Docs](https://img.shields.io/badge/docs-fetchlayer.dev-0a7cff.svg)](https://fetchlayer.dev/documentation)

The official Python SDK for [FetchLayer](https://fetchlayer.dev/), the public-data API for 41 platforms: Reddit, X/Twitter, TikTok, Instagram, YouTube, Threads, Bluesky, Google Search and Maps, app stores, ad libraries, review sites and marketplaces, returned as clean JSON.

> **Full release coming.** This early release reserves the `fetchlayer` name on PyPI. Version 0.1.0 brings typed sync and async clients for every FetchLayer endpoint, typed errors, automatic retries, cursor pagination and ready-made tools for AI agents.

## Quick start

**Use it from your AI agent (no code):**

```bash
npx fetchlayer
```

This connects FetchLayer's [MCP server](https://fetchlayer.dev/mcp) to Claude Code, Codex, Cursor, VS Code and other clients. Signup is free.

**Use it from code:**

```bash
pip install fetchlayer
```

Until 0.1.0 ships, call the REST API at `https://api.fetchlayer.dev` with your key, as described in the [documentation](https://fetchlayer.dev/documentation).

## Links

- [Get an API key](https://fetchlayer.dev/signin): 30 free requests, no card
- [Documentation](https://fetchlayer.dev/documentation): every platform and endpoint
- [MCP server](https://fetchlayer.dev/mcp)
- [Pricing](https://fetchlayer.dev/pricing): per request

## License

MIT. See [LICENSE](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/LICENSE).
