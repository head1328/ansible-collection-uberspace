# head1328.uberspace.mariadb

Adds the MariaDB databases from `mariadb_databases` with `CREATE DATABASE`.
Undeclared databases are reported, never removed.
Sets `mariadb_password` from the `[client]` section of `~/.my.cnf` for use in later roles, e.g. a service `environment`.

See the [collection README](../../README.md) for usage.
