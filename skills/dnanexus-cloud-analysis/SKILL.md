---
name: dnanexus-cloud-analysis
description: "How to call DNAnexusAgent's tools to read DNAnexus projects, files and jobs."
---

# Calling DNAnexusAgent

This skill says how to call the DNAnexusAgent extension's tools. For the method itself, use the BAAM skill `workflow-management`.

## Tools

- `dnanexus_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `dnanexus_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.
- `dnanexus_write`: changes data on a declared write route. It is marked destructive, so Biorouter asks you before every call.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `api` | `https://api.dnanexus.com` | `DNANEXUS_API_TOKEN` (bearer) | POST `/system/find*`, POST `/system/describe*`, POST `/system/resolveDataObjects`, POST `/system/whoami`, POST `/*/describe`, POST `/*/*/describe`, POST `/*/listFolder`, POST `/*/getDetails`, POST `/*/listProjects` | POST `/project-new`, POST `/*/newFolder`, POST `/*/move`, POST `/*/clone`, POST `/*/rename`, POST `/*/addTags`, POST `/*/removeTags`, POST `/*/setProperties`, POST `/*/setDetails`, POST `/*/run`, POST `/*/*/run`, POST `/*/terminate` |

## Rules

- Call `dnanexus_status` first. It shows which targets are configured and which
  settings are missing, without showing any value.
- Pass `path` relative to the target's base URL, for example `/system/findProjects`. Put
  query values in `query`, not in the path.
- A full URL is accepted only on the target's own host. The extension refuses any
  other host, so do not try to reach other services through it.
- Never put a credential in a tool argument. The extension attaches it.
- `dnanexus_write` changes data. Use it only for what the person asked for; Biorouter asks them to approve every call.
