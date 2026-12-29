FROM docker.io/library/alpine:3.22@sha256:49340b346798875b5592e5d420241f2f9cfba5f47e62ebb1446a1b34734e898f AS base

FROM base AS app
RUN apk add --no-cache busybox-extras
COPY index.html /srv/index.html
CMD ["httpd", "-f", "-p", "8080", "-h", "/srv"]

FROM base AS machine
RUN apk add --no-cache openrc shadow sudo coreutils && test -x /sbin/init
CMD ["/sbin/init"]
