# head1328.uberspace.php

Writes one file `~/.config/php/<name>.ini` per entry in `php_ini` and reloads PHP-FPM when a file changes.
The files apply to PHP-FPM and the CLI.
Undeclared files are only removed with `marvin_purge: true`, and only if this collection created them.

See the [collection README](../../README.md) for usage.
