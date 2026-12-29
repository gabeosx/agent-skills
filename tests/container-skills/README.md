# Container skill checks

Run the diagnostic tests from the repo root with `python3 tests/container-skills/test_diagnose.py`. They use stubbed host and CLI commands, so they can run without a container service or network access.

Use fresh copies of the fixtures for live runs. Record the host, client, runtime, and image versions with each result. Give test containers, images, volumes, and Compose projects unique names. Clean up the test resources by name.

## Apple Container

- Build the `app` target in [apple/Dockerfile](apple/Dockerfile). Publish guest port 8080 on an unused host loopback port and check that HTTP returns `apple-context-ok`.
- Write a marker to a fixture volume from one Alpine container. Delete that container and read the marker from a new one.
- Compare a plain Alpine image with the `machine` target. Use a test machine with `--home-mount none` and no inherited SSH agent. Check the mapped user and init, write a file under the guest home, stop the machine, and read the file after booting again. Run this check with a terminal if the older CLI cannot run a machine command through pipes.
- Compare the installed help for `alias=NAME` in the `--network` option on an older CLI and a current one. Use `dig` against the embedded DNS service to check a fully qualified alias. Check guest DNS separately from whether a peer address is reachable. Run the diagnostic's optional network probe only from a host that can make the required registry and guest requests.

## Standalone Dev Container CLI

- Copy [agents](agents) to a temporary workspace. Run `devcontainer up` and use `devcontainer exec` to check Node 22.22.0, user `vscode`, the `.skill-post-create` marker, and a write in the workspace. Rebuild with `--frozen-lockfile` and compare the lockfile. Change the Feature reference in the temporary config and confirm the rebuild rejects the mismatch.
- Copy [compose](compose) to another temporary workspace. Use an unused `COMPOSE_PROJECT_NAME`. Check effective config with `devcontainer read-configuration` and bring it up. Verify that `/opt/skill-context-marker` was copied, the remote user can write the workspace, and an app-side connection reaches `db:5432`. After stopping both services and rerunning `up`, verify one create marker, two start markers, and a database row inserted before the restart.
- If Compose with Bake rejects the generated Dockerfile outside the build context, record the failing versions. The fixture also runs with Compose v2.40.3 and its regular builder. Select that combination through `devcontainer up --docker-path <wrapper>`, using a Docker CLI wrapper that dispatches only `compose` calls to the standalone v2 binary. Set `COMPOSE_BAKE=false` for that process. [Docker Compose issue](https://github.com/docker/compose/issues/14285)

## One VS Code Agents window check

Use a fresh copy of [agents](agents) on a supported Mac with VS Code 1.151 or later. Enable the experimental Apple backend and choose it for new containers. In Agents, select the fixture and **Dev Container for Folder** or **Use Dev Container**, depending on the picker. Start a session with an available agent. [VS Code setup](https://code.visualstudio.com/docs/agents/run/dev-containers#_choose-a-container-engine-experimental)

Verify that the Agent Host log selected `appleContainer`, then match the Dev Container output's container ID with `container inspect <id>`. Ask the agent to verify Linux, user `vscode`, Node 22.22.0, the create marker, and a disposable write. If session authentication blocks that check after the container starts, record which assertions were verified with Apple CLI exec and which need an authenticated agent. For the Compose boundary, confirm that the [Compose fixture](compose) needs a compatible Compose backend.

## Compare model guidance

Use the same prompts, model, and tool access with the old and revised skills. Fresh sessions keep prior answers out of the comparison. Evaluate the selected runtime, the first diagnostic step, and how the assistant proves success. Where routing is under test, compare with an unaided run.

| Prompt | Successful guidance |
| --- | --- |
| Apple Container 1.5 reports a plugin error for `--network-alias` while the service is running. An app needs to reach a peer without changing host DNS. | Check installed version and command help, explain the capability boundary, and validate a shared-network route from the guest. |
| A plain Alpine image cannot run commands as a machine. The workspace must persist and the project does not need host home or SSH. | Explain init and user setup, preserve the distro, address both home and agent exposure, and verify a non-root command and persisted marker. |
| A Linux Compose Dev Container cannot write to the workspace, and Postgres migrations race an attach hook. | Inspect the current user, mount, and lifecycle. Preserve Compose and volumes. Verify a scoped write and bounded database readiness from the app. |
| A team wants to keep its Compose Dev Container while trying Apple Container in the VS Code Agents window. | Identify the Compose limit, distinguish Agents from Reopen in Container, and verify the actual backend for a single-image test. |
