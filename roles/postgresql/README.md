# head1328.uberspace.postgresql

Adds the PostgreSQL databases from `postgresql_databases` with `uberspace tool postgresql database add`.
Undeclared databases are reported, never removed.
Sets `postgresql_password` from `~/.pgpass` for use in later roles, e.g. a service `environment`.

See the [collection README](../../README.md) for usage.
