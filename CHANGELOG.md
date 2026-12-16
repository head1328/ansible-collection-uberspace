# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-12-16

### Added

- `postgresql_databases` adds PostgreSQL databases via the Uberspace CLI
  and reads the password from `~/.pgpass` into `postgresql_password`.
- `mariadb_databases` adds MariaDB databases and reads the password from
  `~/.my.cnf` into `mariadb_password`. Databases are never removed.
- `schedule` on a service runs it as a oneshot unit started by a systemd
  timer.
- `php_ini` writes `~/.config/php/<name>.ini` and reloads PHP-FPM on
  changes.
- `sieve` on a mail user uploads and activates a Sieve script via
  ManageSieve.
- `web_logs` enables web logs such as `caddy-access`.
- New role `home` copies `home_files` into the home directory, e.g.
  scripts into `~/bin`.

### Changed

- A missing service `workdir` is created.

## [0.2.0] - 2026-12-11

### Added

- `web_htpasswd` writes `/var/www/virtual/<user>/.htpasswd` for Basic
  Auth in `.htaccess`, with hashes from the inventory.
- `files` on a web domain gives it its own docroot instead of the
  default symlink to `html` and copies the files into it.

## [0.1.0] - 2026-12-07

### Added

- Declarative configuration of Uberspace 8 asteroids via the Marvin API:
  asteroid settings, SSH keys, tool versions, web domains, backends and
  headers, mail domains, users and forwards.
- Systemd user services with `service_units`, including a separate
  environment file with mode `0600`.
- Undeclared objects are reported, and only removed with
  `marvin_purge: true`. Global backends and headers of the asteroid are
  left alone.

[0.3.0]: https://codeberg.org/head1328/ansible-collection-uberspace/releases/tag/0.3.0
[0.2.0]: https://codeberg.org/head1328/ansible-collection-uberspace/releases/tag/0.2.0
[0.1.0]: https://codeberg.org/head1328/ansible-collection-uberspace/releases/tag/0.1.0
