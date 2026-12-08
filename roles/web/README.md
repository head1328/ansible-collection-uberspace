# head1328.uberspace.web

Manages web domains with their backends and headers from `web_domains`.
Undeclared objects are reported, and only removed with `marvin_purge: true`.
Global backends and headers of the asteroid are left alone.
`web_htpasswd` writes `/var/www/virtual/<user>/.htpasswd` for Basic Auth in `.htaccess`.

See the [collection README](../../README.md) for usage.
