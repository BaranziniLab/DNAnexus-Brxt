---
name: dnanexus-cloud-analysis
description: Use DNAnexusAgent when working with DNAnexus platform data, API resources, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# DNAnexusAgent Skill

Use this extension to inspect DNAnexus projects, objects, jobs, and workflows. Prefer read-only calls; any write or job-launch operation requires explicit allow_mutation=true.

## Operating rules

- Start with `get_dnanexusagent_status` to confirm whether credentials and base URLs are configured.
- Use `get_dnanexusagent_request_plan` before any endpoint that may create, update, launch, upload, or delete a resource.
- Prefer read-only `GET` requests through `call_dnanexusagent_api` while exploring.
- Do not pass `allow_mutation=true` unless the user has explicitly approved the exact operation, target resource, and expected side effect.
- Preserve platform IDs, versions, owners/authors, timestamps, and URLs in any report.
- Never print API tokens, passwords, bearer headers, or session cookies.

## Useful starting endpoints

- `/system/findProjects`
- `/project-xxxx/describe`
- `/class-xxxx/describe`
