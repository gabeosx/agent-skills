# Dev Container workflows

Use the [Dev Container configuration reference](https://containers.dev/implementors/json_reference/) for properties and [official Features](https://github.com/devcontainers/features) to check available packages.

## Debug the effective configuration

Run from the repo root. For repos with multiple configs, pass `--config` with the intended config consistently to each command.

```bash
devcontainer read-configuration --workspace-folder "$PWD"
devcontainer up --workspace-folder "$PWD"
devcontainer exec --workspace-folder "$PWD" sh -c 'id; pwd; test -w .'
```

Check the runtime behind the client, including remote Docker contexts where the daemon might not see the same host paths. Use the command output and logs to distinguish config resolution, build, run, and lifecycle failures. Confirm that required tools run in the remote environment and use a bounded check for any dependency the app needs.

## Keep build paths and users explicit

For `.devcontainer/devcontainer.json` with a Dockerfile in the same directory and a build context at the repo root, use:

```json
{
  "build": {
    "dockerfile": "Dockerfile",
    "context": ".."
  }
}
```

A `COPY` source is relative to the build context. The path to the Dockerfile is relative to the config. Verify that workspace mounts expose the intended files and that they do not mask build artifacts the app needs. On a Linux bind mount, compare host and guest UID/GID with file ownership and check the effective `updateRemoteUserUID`. It normally defaults to true on Linux. If a custom `remoteUser` is needed, make sure it exists in the image and verify a real write as that user before adding a permissions workaround.

## Run an app with a sidecar

Attach to the app's service. From that service, connect to a dependency using the Compose service name and its internal port, such as `db:5432`. Use a suitable health check and `depends_on` with `service_healthy` when the dependency must be ready before app startup. For migrations and tests, keep a deadline on readiness checks and make retries safe.

Distinguish editor forwarding from engine-level port publishing. Forward the app port if the editor user needs it. Publish a port only when another process outside the network needs it, and use host loopback for local-only access. Keep database-only traffic on the service network when possible. [Docker Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/)

If Compose reports a Bake filesystem entitlement error for a generated `Dockerfile-with-features` under a temporary directory, record the Dev Container CLI, Compose, and Buildx versions and check for the known compatibility issue before editing the project. Compare with a supported tool combination or the project's prebuilt app image where it fits. [Compose build issue](https://github.com/docker/compose/issues/14285)

## Pin the inputs that matter

Use the project's package manager for workspace dependencies. Use [Playwright's Docker guidance](https://playwright.dev/docs/docker) when the project needs browser system packages and align the installed browsers or image with the project's Playwright version. Feature references, Feature options, image pins, and app dependencies can have separate update policies. Verify tools after rebuilding, and check that the standalone CLI and the editor each honor the lock and configuration assumptions you rely on.
