# head1328.uberspace.web

Manages web domains with their backends and headers from `web_domains`.
Undeclared objects are reported, and only removed with `marvin_purge: true`.
Global backends and headers of the asteroid are left alone.
A domain with `files` gets its own docroot with these files instead of the default symlink to `html`.
`web_htpasswd` writes `/var/www/virtual/<user>/.htpasswd` for Basic Auth in `.htaccess`.
`web_logs` enables logs such as `caddy-access`.

See the [collection README](../../README.md) for usage.
