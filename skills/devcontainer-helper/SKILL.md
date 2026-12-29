---
name: devcontainer-helper
description: Create, update, validate, or troubleshoot Dev Containers, GitHub Codespaces, and devcontainer.json. Use for image, Dockerfile, or Compose-based development environments, Features and lockfiles, workspace permissions, service readiness, and lifecycle hooks in the CLI, CI, or an editor.
metadata:
  version: "1.2.0"
---

# Dev Container Helper

## Start with the environment the project already uses

Find the active `devcontainer.json` and read the referenced image, Dockerfile, Compose files, scripts, and lockfiles. Repos can have several configs. Identify the target workspace, config, client, engine, and platform before editing. Keep edits to existing JSONC small so comments and unrelated settings survive. Review what a config runs before bringing up an unfamiliar project, especially host-side `initializeCommand`, mounts, privileges, and credential forwarding.

| Project need | Start here |
| --- | --- |
| One development container with standard tools | Use the existing image or an appropriate multi-architecture dev image. For a new repo, adapt the [minimal template](assets/devcontainer-template.json). |
| One container with project-specific system dependencies | Use `build.dockerfile` and set `build.context` where the Dockerfile needs it. Resolve paths from the config file and confirm what the build copies. |
| App plus a database, cache, or broker | Use the repo's Compose file with `dockerComposeFile`, `service`, and the correct `workspaceFolder`. Connect from the app by Compose service name and container port. Check readiness before migrations or tests. |

Use sidecars for app dependencies. Run Compose projects on a Docker-compatible backend that the chosen client supports. If tests actually need a Docker API, inspect the required privileges and trust boundary before proposing a host socket or Docker-in-Docker. A mounted Docker socket can control the host Docker engine.

Check current image manifests for the target architecture. Preserve a repository-pinned distro and use a verified explicit tag for new setups. Use the [decision guide](references/decision-guide.md) for Feature sources, Codespaces, Podman, Windows, and OCI authentication. These targets need individual validation.

## Put setup where it belongs

- Use a supported Feature for reusable tooling, a Dockerfile for substantial system setup or build caching, and project tooling and lockfiles for app dependencies. Verify Feature IDs and architecture support. Use the project's Playwright version to install corresponding browsers and OS dependencies.
- Use a create hook for workspace-dependent setup, a start hook for actions needed on every restart, and an attach hook for editor-specific tasks. Keep repeated hooks idempotent and check `waitFor` before making setup a prerequisite for attach. Keep work that requires an instance or credentials out of Codespaces prebuilds. Use an ordered command or script when steps depend on each other, since object-form commands can run in parallel.
- Use the image's intended user or set `remoteUser` to an account the image actually provides. On Linux, inspect UID/GID and the actual mount before changing ownership. Keep container-wide settings, editor settings, and the remote process environment in their respective scopes. Declare secret names where needed and keep secret values outside committed files and images.
- Keep committed Feature locks in sync with the repo's workflow. Standalone Dev Container CLI 0.87 and later generate locks by default for Features. Use `--frozen-lockfile` where CI expects an existing lock to stay unchanged. CLI 0.92 and later require Node.js 22 or newer on the CLI host. Dependabot's `devcontainers` ecosystem updates Feature references. Check runtime version options and project dependencies through their own update policies. [Dev Container CLI changelog](https://github.com/devcontainers/cli/blob/main/CHANGELOG.md) · [Dependabot Feature updates](https://docs.github.com/en/code-security/reference/supply-chain-security/supported-ecosystems-and-repositories#dev-containers)

For OCI assets across an untrusted registry boundary, use the CLI's supported authentication hardening and verify any cross-origin authentication hosts independently. The [decision guide](references/decision-guide.md#harden-oci-authentication) covers reviewed host mappings.

## Verify as the intended user

With the targeted CLI and engine, use `devcontainer read-configuration` for config selection, `devcontainer up` for startup, and `devcontainer exec` to check the user, workspace writes, tools, or tests. A successful build only proves the image built. Verify app readiness and startup behavior separately, then use the relevant editor for attach or forwarding issues. [Validation checklist](references/validation.md) · [Troubleshooting examples](references/workflows.md)

For editor-specific setup or troubleshooting, VS Code’s experimental Apple Container option uses Apple’s `container` CLI for new sessions in the **Agents window**. It excludes Compose and terminal sandboxing. If VS Code falls back to Docker, the session runs on the Docker engine. Check which engine started the session before diagnosing. [VS Code Agents engine guide](https://code.visualstudio.com/docs/agents/run/dev-containers#_choose-a-container-engine-experimental)
