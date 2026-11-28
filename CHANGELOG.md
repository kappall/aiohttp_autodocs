# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-11-28

### Added
- Added frozen dataclasses `QueryParam` and `PathParam` (exported from `aiohttp_autodocs`) for typed query and path parameter declarations in `@docs()`.
- Added `global_security` to `OpenAPIConfig` to emit a top-level `security` requirement in the generated OpenAPI spec (can be overridden per route with `@docs(security=[])`).

### Breaking Changes
- Bare tuples in `@docs(query_params=...)` and `@docs(path_params=...)` are no longer accepted and now raise `TypeError`. Migrate to `QueryParam` and `PathParam`:

| Before | After |
|---|---|
| `("name", "string", "desc", False)` | `QueryParam("name", description="desc")` |
| `("alarm_id", "integer", "The PK")` | `PathParam("alarm_id", openapi_type="integer", description="The PK")` |

[Unreleased]: https://github.com/kappall/aiohttp_autodocs/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/kappall/aiohttp_autodocs/compare/v0.1.8...v0.2.0
