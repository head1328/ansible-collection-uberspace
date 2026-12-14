# head1328.uberspace.service

Manages systemd user services in `~/.config/systemd/user` from `service_units`.
The `environment` of a service goes into a separate file with mode `0600`.
A missing `workdir` is created.
A service with `schedule` runs as a oneshot unit, started by a timer with `OnCalendar=` set to the `schedule` value.
Undeclared units are only removed with `marvin_purge: true`, and only if this collection created them.

See the [collection README](../../README.md) for usage.
