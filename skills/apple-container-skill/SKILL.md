---
name: apple-container-skill
description: Run and troubleshoot Linux containers with Apple's container CLI on Apple silicon. Use for Docker Desktop migration, OCI images and builds, mounts, DNS and port publishing, Apple Container startup failures, and persistent Linux workspaces with container machine, and experimental local Kubernetes.
metadata:
  version: "1.4.0"
---

# Apple Container

Apple Container is Apple’s Linux container runtime for macOS. The `container` CLI talks to Apple’s services on the Mac. Both `container run` and `container machine` use those services.

## Choose how to run the workload in Apple Container

- Use `container run` for a one-shot Linux command, a disposable project shell, or a single OCI service. Bind-mount the project for source files and use a named volume for data that must survive container replacement.
- Use `container machine` when the user needs a full Linux workspace or an init system for services. Keep the requested distro and build a machine-ready image if needed. If the goal is just to keep tools and project data, a built image and named volume can also meet it with an ordinary container.

- Use Apple's experimental cluster support only when the task needs a local Kubernetes API. Check the installed command surface and kubeconfig effects in the [local cluster workflow](references/workflows.md#use-an-experimental-local-kubernetes-cluster).

## Check what can migrate from Docker

Inspect how the project starts. A Dockerfile or OCI image can usually carry over to Apple Container. Keep projects that rely on Compose or the Docker API on their existing Docker-compatible engine unless the user asks to redesign the workflow.

## Establish support before acting

Check `sw_vers -productVersion`, `uname -m`, `command -v container`, `container --version`, and `container system status`. Current releases target Apple silicon with macOS 26 or later. Use a supported Mac for Apple Container. Check that the CLI and service versions match. Before working with untrusted images, archives, or clusters, check the current signed release and its security fixes. For an older CLI, use `container help <command>` and the documentation for that release before relying on flags or output fields. [Apple release notes](https://github.com/apple/container/releases)

If the executable is missing from PATH, check `/usr/local/bin/container` for Apple's installer. Start the service if the task needs it and status shows it is stopped. The first start can need a kernel download. Distinguish a stopped service from a shell that lacks access to launchd or XPC.

For a confusing environment, run [scripts/diagnose.sh](scripts/diagnose.sh) using its path relative to this skill's installed directory. The default gathers host, CLI, and service status. Pass `--probe <trusted-alpine-image>` only when a pull and guest network requests are appropriate.

## Prove the workflow at the right boundary

- **Build.** Check the selected Dockerfile and context before changing the builder. Prefer a native arm64 image when available. Verify any required amd64 path on the installed runtime and check for Rosetta or image-platform errors separately from build failures.
- **Network.** First identify the direction. For Mac-to-container HTTP, have the app listen on the guest interface, publish to host loopback for local-only access, and verify the expected response from macOS. For peer or host-service access, follow the relevant DNS and routing checks in the troubleshooting guide.
- **Machine.** Treat machine images as trusted code. Machines normally share the macOS home read-write and forward the SSH agent, and the guest has broad Linux privileges. Choose `--home-mount ro` or `none` up front where appropriate and account for SSH agent forwarding separately. Verify a command as the mapped user, then check persistence across a stop and restart.
- **Cleanup.** Prefer graceful stops. Remove task-owned resources by name if cleanup is needed. Check ownership before touching an existing builder, volume, or machine. Coordinate before stopping shared services or changing host DNS, VPN, firewall settings, or kernel isolation defaults.

## Related workflows

- [Workflows](references/workflows.md) for project shells, app builds, persistent machines, and storage.
- [Troubleshooting](references/troubleshooting.md) for startup, builder, DNS, ports, or machine boot failures.
- [Upstream references](references/commands.md) for release-specific syntax.

For editor-specific setup, VS Code Remote SSH into a machine and the experimental Apple engine in the VS Code Agents window are separate workflows. For an Agents window Dev Container, check client support and the actual selected engine. See the [VS Code Agents engine guide](https://code.visualstudio.com/docs/agents/run/dev-containers#_choose-a-container-engine-experimental).
