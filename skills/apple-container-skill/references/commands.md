# Apple Container upstream references

Start with `container --version` and `container help <command>`. Use the tagged upstream docs when comparing instructions with an older installed CLI.

- [Releases and signed installer packages](https://github.com/apple/container/releases)
- [1.8.0 command reference](https://github.com/apple/container/blob/1.8.0/docs/command-reference.md)
- [1.8.0 networking guide](https://github.com/apple/container/blob/1.8.0/docs/networking.md)
- [1.8.0 machine guide](https://github.com/apple/container/blob/1.8.0/docs/container-machine.md)

For 1.x configuration, use the documented `~/.config/container/config.toml` settings and inspect the effective configuration with `container system property list` when needed. The older `get`, `set`, and `clear` property commands do not apply to 1.x. [Apple 1.0.0 release notes](https://github.com/apple/container/releases/tag/1.0.0)
