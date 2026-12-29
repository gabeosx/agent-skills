# Apple Container workflows

Use the project's existing tags and a task-specific name for new resources. Pin a trusted image by digest when a reproducible check matters.

## Run a tool against a project

Mount just the project. Use a read-only mount for inspection and a writable one when the tool must edit files.

```bash
container run --rm -v "$PWD:/work:ro" -w /work docker.io/library/alpine:3.22 \
  sh -c 'uname -m; ls -la'
```

Use a noninteractive command for scripts and automation. Add `-it` for a human terminal. If private Git access is required, consider scoped SSH agent forwarding for a trusted workload. Avoid copying private keys into an image or workspace.

## Build and publish an app locally

Run from the intended build context. If both a Dockerfile and Containerfile exist, select the intended file explicitly. In a monorepo, check which paths the Dockerfile copies and which paths the ignore file excludes.

```bash
container build -f Dockerfile -t local/project:dev .
container run --rm -d --name project-dev -p 127.0.0.1:8080:8080 local/project:dev
curl --fail --show-error http://127.0.0.1:8080/
container stop project-dev
```

This example assumes the app listens on guest port 8080. Check the body or health data to confirm a real response from this app. For a short fixture, poll readiness with a deadline. Use a BuildKit secret mount for build credentials. Registry login and build secrets solve different problems.

A builder may remain running for reuse. If cache or resource use is a problem, inspect the active builder and its ownership before stopping, recreating, or deleting it.

## Keep the data that needs to survive

Bind-mount source when the Mac and Linux tools should see the same files. Use a named volume for database data, caches, or dependency trees that should stay in Linux. A bind mount can hide files the image already contains at its target path.

Verify volume persistence by writing a marker, removing the first container, and reading the marker in a second container with the same named volume. Use distinct volumes for concurrent tests. Some database images want a subdirectory within a fresh volume, such as a `PGDATA` path below the mount, because the volume root can contain `lost+found`.

## Start a machine that can boot

Use a trusted image with a working `/sbin/init` and the user setup tools listed by Apple. Start from the requested distro. Plain Alpine 3.22 can run commands with its packaged init on 1.8.0. For its OpenRC runlevels and services, add OpenRC and keep the packaged `/sbin/init`. For Ubuntu or Debian, start from Apple's systemd-ready example and verify the exact image you build.

```bash
container machine create --name project-dev --home-mount none --cpus 2 --memory 2G \
  local/project-machine:dev
container machine run -n project-dev -- sh -c 'id; printf "%s\n" "$HOME"; pwd'
container machine stop project-dev
```

The Linux home normally lives under `/home/<user>`. When a host home is mounted it appears at `/Users/<user>`, and the starting directory can follow the host directory. Use the Linux home for a persistence marker and read it after stopping and running the named machine again. Keep scripted runs free of `-i` when the enclosing script reads from stdin. If an older CLI reports “Operation not supported by device” through a pipe, retry from a terminal before diagnosing guest boot. Machine configuration changes may take effect on the next boot. Deleting a machine also deletes its persistent root filesystem.

For a test involving a host with a loaded SSH agent, use an isolated host or ensure the machine launch does not inherit an agent socket. `--home-mount none` only controls the home mount. [Machine image requirements and host integration](https://github.com/apple/container/blob/1.8.0/docs/container-machine.md)

## Connect private dependencies or sockets

Keep registry credentials in the runtime's credential store. The default registry scheme is HTTPS. Use explicit HTTP only for a trusted local registry that requires it. For private build dependencies, prefer a secret mount or a trusted, narrowly scoped SSH agent connection using the options supported by the installed builder.

A socket that already exists on the Mac goes into a container as a bind mount. Use `--publish-socket` in the opposite direction, when a guest process creates the socket and the Mac needs to reach it. Test with the actual non-root client and check permissions on both endpoints. Keep Docker engine sockets out of workloads that do not need Docker API access.

Use `-e NAME=value` or an explicit environment file for reproducible setup. A bare `-e NAME` intentionally inherits from the Mac. Keep the runtime's default masked paths, read-only paths, and kernel isolation settings unless the task requires a reviewed change.

## Reclaim space from a running container

Use `container clean <name>` for a specific running container when its filesystem or attached named volumes retain unused blocks. Check the container's storage first and after cleanup. Stop or delete resources by name when appropriate for the task. Keep unrelated images, volumes, and builder state out of cleanup.

## Use an experimental local Kubernetes cluster

Check the installed CLI before translating a command from an earlier release. Apple Container 1.5 uses `container k8s`. The 1.8 command reference uses `container cluster` and supports local workers. Use a disposable, named cluster. Creation and deletion can update the host kubeconfig, so check the current context and direct `kubectl` checks to the intended cluster.

Follow the matching upstream image workflow. Apple Container 1.7.1 removed `load-image` and added `--shared-image-store` as an option on `container cluster create`. Check the cluster plugin's own lifecycle commands and verify teardown removed the intended kubeconfig entry. Older clusters may not appear in the current plugin's cluster list. [1.7.1 release notes](https://github.com/apple/container/releases/tag/1.7.1) · [1.8.0 cluster command reference](https://github.com/apple/container/blob/1.8.0/docs/command-reference.md#container-cluster-management)
