# Changelog

All notable changes to the `fetchlayer` Python SDK. The format follows [Keep a Changelog](https://keepachangelog.com/), and the project uses [semantic versioning](https://semver.org/).

## 0.1.0 (2026-12-19)

First full release.

- Typed sync (`FetchLayer`) and async (`AsyncFetchLayer`) clients for every FetchLayer endpoint: 41 platforms and the account API, 306 endpoints, generated from FetchLayer's OpenAPI specs.
- Pydantic v2 response models checked against live API responses. Fields the specs omit were added from live data, and fields the API adds later are kept, never rejected.
- Typed errors (`BadRequestError`, `RateLimitError`, `ServiceUnavailableError`...) with the API's `code`, `retryable`, `Retry-After` and request id.
- Automatic retries on 429/502/503/504 and network errors, honouring `Retry-After`.
- `*_pages()` / `*_items()` cursor iterators, including X/Twitter search `partial_results`.
- `timeout_ms` passed through to the API, with the HTTP timeout raised to match.
- `fetchlayer.tools`: ready-made tool definitions for OpenAI (Chat Completions and Responses), Anthropic and LangChain, plus `call_tool()`.
- `AGENTS.md` and `llms.txt` for AI coding agents.

## 0.0.2 (2026-12-19)

- Placeholder README: `npx fetchlayer` for AI agents, `pip install fetchlayer` for code.

## 0.0.1 (2026-12-19)

- Name reservation on PyPI.
