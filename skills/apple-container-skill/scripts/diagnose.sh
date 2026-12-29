#!/bin/bash
set -u

usage() {
  printf '%s\n' 'Usage: diagnose.sh [--probe <trusted-alpine-image>]' \
    'With no arguments, report host, CLI, and service status.' \
    '--probe pulls the specified image and checks guest DNS and HTTPS to example.com.'
}

run_check() {
  local label=$1 result
  shift
  printf '\n== %s ==\n' "$label"
  if "$@"; then
    printf 'OK: %s\n' "$label"
  else
    result=$?
    printf 'FAILED: %s (exit %s)\n' "$label" "$result" >&2
    return "$result"
  fi
}

probe_image=
case $# in
  0) ;;
  1)
    if [[ $1 == --help || $1 == -h ]]; then
      usage
      exit 0
    fi
    usage >&2
    exit 2
    ;;
  2)
    if [[ $1 != --probe || -z $2 || $2 == -* ]]; then
      usage >&2
      exit 2
    fi
    probe_image=$2
    ;;
  *)
    usage >&2
    exit 2
    ;;
esac

host_os=$(uname -s) || exit 1
arch=$(uname -m) || exit 1
printf 'Host: %s %s\n' "$host_os" "$arch"
if [[ $host_os != Darwin || $arch != arm64 ]]; then
  printf '%s\n' 'Current Apple Container releases require Apple silicon and macOS 26 or later.' >&2
  exit 1
fi

os_version=$(sw_vers -productVersion) || exit 1
printf 'macOS: %s\n' "$os_version"
os_major=${os_version%%.*}
if [[ ! $os_major =~ ^[0-9]+$ ]] || (( 10#$os_major < 26 )); then
  printf '%s\n' 'This macOS version is outside the current Apple Container support baseline.' >&2
  exit 1
fi

if ! cli=$(command -v container); then
  if [[ ! -x /usr/local/bin/container ]]; then
    printf '%s\n' 'Apple container CLI not found. Check https://github.com/apple/container/releases.' >&2
    exit 1
  fi
  cli=/usr/local/bin/container
fi
printf 'CLI: %s\n' "$cli"

run_check 'CLI version' "$cli" --version || exit 1
run_check 'Service status' "$cli" system status || exit 1

if [[ -n $probe_image ]]; then
  run_check 'Image pull (host registry access)' "$cli" image pull "$probe_image" || exit 1
  probe_status=0
  run_check 'Guest DNS' "$cli" run --rm "$probe_image" timeout 10 nslookup example.com || probe_status=1
  run_check 'Guest HTTPS' "$cli" run --rm "$probe_image" wget -T 5 -O /dev/null https://example.com/ || probe_status=1
  exit "$probe_status"
fi
