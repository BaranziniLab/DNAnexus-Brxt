# DNAnexusAgent

MCP access to DNAnexus project, file, app, workflow, and job metadata with guarded API calls for cloud bioinformatics runs.

This repository follows the BioRouter `.brxt` extension convention used by `SPOKEAgent` and `UCSFOMOPAgent`: a root `manifest.json`, Python package under `src/`, and optional bundled skills under `skills/`.

## Tools

- `get_dnanexusagent_status`: report configured environment variables without revealing secrets.
- `get_dnanexusagent_request_plan`: explain whether an API request is read-only or requires explicit mutation approval.
- `call_dnanexusagent_api`: call a platform API endpoint with write methods blocked unless `allow_mutation=true`.
- `summarize_dnanexusagent_resource`: summarize a JSON export or API payload without making a network call.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `DNANEXUS_API_TOKEN` | true | true | DNAnexus API token |
| `DNANEXUS_API_SERVER` | false | false | DNAnexus API server |
| `DNANEXUS_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/dnanexusagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/dnanexusagent.brxt
```

Add the required secrets with `--secret KEY=value` or configure them in the BioRouter UI.

## License

Apache-2.0. See `LICENSE`.
