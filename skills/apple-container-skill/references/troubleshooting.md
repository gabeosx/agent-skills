# Troubleshoot Apple Container

Make one check at a time and keep the first failing command and error. Use a known-good fixture to separate runtime failures from project failures. Review logs before sharing them for troubleshooting.

## CLI, service, or builder

- **Command missing or plugin unavailable.** Check the exact executable, CLI version, and `container help <command>`. Docker spellings and options from newer releases can produce a plugin-style error. If a documented command fails too, check the client and server versions, installation method, and available plugins. Keep installer and package-manager updates with their original installation method.
- **Service unavailable.** Check `container system status`. A stopped service, a missing kernel, and a shell without launchd access require different steps. Inspect the service's recent logs with `container system logs --last 5m` when supported. Avoid resetting the installation or stopping a service that is supporting other tasks.
- **Build fails before copying inputs.** Check the context directory, ignore rules, the intended Dockerfile, and `container builder status`. A clean build of a tiny fixture that uses `COPY` helps distinguish project errors from builder issues. Apple 1.7.1 fixed a BuildKit regression involving missing build context. [Apple 1.7.1 release notes](https://github.com/apple/container/releases/tag/1.7.1)
- **Image runs on CI but fails on the Mac.** Check which architecture the image manifest provides and which platform was selected. Check the installed Rosetta support for amd64 workloads. Keep an amd64-only workload on a suitable backend if it depends on behavior the local runtime cannot provide.

## Network failures by direction

| Symptom | First useful check |
| --- | --- |
| Image will not pull | Check host-side registry name resolution, reachability, and registry credentials. Guest DNS is a separate test. |
| Mac cannot reach the app | Check the app's guest listener, then the requested publish address and host port. For local-only access publish on `127.0.0.1` on the Mac and bind the app to `0.0.0.0` in the guest. Test the expected HTTP response from the Mac. |
| Guest cannot reach a peer | Confirm that both guests share the intended network. Try the peer IP or its configured fully qualified name to distinguish routing from naming. Check the runtime's network-specific DNS rules before assuming a bare Compose service name works. |
| Guest cannot resolve external names | Inspect guest resolver settings and try a name lookup. Compare with host resolution. If only the guest fails, look at DNS policy, VPN routes, or endpoint filtering before changing the app. |
| Guest cannot reach a Mac service | Check where the host service listens and which address the guest can reach. Docker's host names are runtime-specific. Apple's localhost DNS mapping is a host configuration change with packet-filter and Private Relay implications. Review Apple's requirements and the existing resolver before making that change. |

Apple added DNS aliases in 1.6.0. Check `container help run` for `alias=NAME` in the `--network` value, for example `--network default,alias=api.test` on the target container. Docker's separate `--network-alias` flag is unavailable. A short alias needs Apple's internal DNS domain. Test a fully qualified alias against the embedded DNS service with `dig @127.0.0.1 -p 2053 api.test` to check the record without changing the Mac's resolver. Verify resolution from the client that needs it before using the name in the app. Guest DNS defaults in `[container.dns]` arrived in 1.7.1 and are separate from the internal naming domain in `[dns]`. [Apple 1.6.0 release notes](https://github.com/apple/container/releases/tag/1.6.0) · [Apple networking guide](https://github.com/apple/container/blob/1.8.0/docs/networking.md#give-a-container-additional-dns-names)

## Mounts, state, and machine boot

- For a bind-mount failure, confirm the exact host path and test `id`, visibility, and a scoped write at the mount target. Check whether the mount masks files from the image. Avoid changing ownership across the whole repo when one mount or one guest account is the issue.
- If a machine exists but a command fails, look at `container machine logs --boot <name>` and verify the image's init and user setup dependencies. Then try `container machine run -n <name> -- id`. Successful creation or inspection alone establishes very little about guest boot.
- Compare `$HOME`, `pwd`, and the expected mount before looking for missing files. If a machine's configuration changed, stop and restart the named machine to test it. Diagnose nested virtualization separately using Apple's hardware and kernel requirements. [Container Machines](https://github.com/apple/container/blob/1.8.0/docs/container-machine.md)
