<img src="https://dashboard.uberspace.de/static/img/logos/uberspace-logo-red_grey.svg" alt="Uberspace" width="300">

# head1328.uberspace

[![CI](https://ci.codeberg.org/api/badges/18531/status.svg?branch=main)](https://ci.codeberg.org/repos/18531)
[![Release](https://img.shields.io/gitea/v/release/head1328/ansible-collection-uberspace?gitea_url=https%3A%2F%2Fcodeberg.org)](https://codeberg.org/head1328/ansible-collection-uberspace/releases)
[![Ansible Galaxy](https://img.shields.io/badge/Ansible%20Galaxy-head1328.uberspace-blue)](https://galaxy.ansible.com/ui/repo/published/head1328/uberspace/)
[![License](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](./LICENSE)
[![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen?logo=renovatebot)](https://codeberg.org/head1328/renovate-config)

Ansible collection for the declarative configuration of Uberspace 8 asteroids.
It uses the Marvin API and manages the asteroid over SSH where the API has no endpoint,
e.g. SSH key types the API does not accept.

The first SSH key has to be added in the dashboard.

## Usage

`requirements.yml`:

```yaml
collections:
  - name: head1328.uberspace
```

`inventory/hosts.yml`:

```yaml
all:
  hosts:
    <username>:
      ansible_host: <hostname>
      ansible_user: <username>
```

```sh
ansible-galaxy collection install -r requirements.yml
```

```sh
ansible-playbook head1328.uberspace.site --check
```

`--check` lists undeclared resources and what would change. Undeclared resources are only deleted with `marvin_purge: true`.

## host_vars

```yaml
marvin_purge: false

asteroid_settings:
  flag_log_php_error: true

ssh_keys:
  - <type> AAAA... user@client-01

tool_versions:
  php: "<version>"

php_ini:
  example:
    memory_limit: 512M

postgresql_databases:
  - <username>_example

mariadb_databases:
  - <username>_example

service_units:
  - name: example
    command: "%h/example/example --port 8080"
    workdir: "%h/example"
    environment:
      EXAMPLE_TOKEN: "{{ vault_example_token }}"
  - name: example-cleanup
    command: "%h/example/example cleanup"
    schedule: "*:0/15"

web_domains:
  - name: example.com
    backends:
      - path: /
        destination: APACHE
      - path: /api
        destination: PORT
        port: 8080
        remove_prefix: true
    headers:
      - path: /
        name: X-Frame-Options
        value: DENY
  - name: downloads.example.com
    files:
      - src: "{{ inventory_dir }}/../files/downloads.example.com/.htaccess"
        dest: .htaccess

web_htpasswd:
  - name: staging
    hash: "{{ vault_web_htpasswd['staging'] }}"

web_logs:
  - caddy-access

home_files:
  - src: "{{ inventory_dir }}/../files/bin/backup.sh"
    dest: bin/backup.sh
    mode: "0755"

mail_domains:
  - name: example.com
    users:
      - name: info
        password: "{{ vault_mail_passwords['info@example.com'] }}"
        keep_forwards: true
        forwards:
          - info@example.org
        sieve: "{{ lookup('file', inventory_dir ~ '/../files/mail/info@example.com.sieve') }}"
```

SSH keys of a type the Marvin API accepts are managed via the API.
Types the API does not accept (currently e.g. post-quantum `ssh-mldsa44-ed25519`)
go into a marked block in `~/.ssh/authorized_keys`. Lines outside the block are left untouched.

Each `php_ini` entry becomes `~/.config/php/<name>.ini`, read by PHP-FPM and the CLI. PHP-FPM is reloaded when a file
changes. Undeclared files are only removed with `marvin_purge: true`, and only if this collection created them.

PostgreSQL databases are added with `uberspace tool postgresql database add`. Undeclared databases are reported, never
removed, since dropping them loses data. The role reads the password from `~/.pgpass` into `postgresql_password`.
In a URL it needs `postgresql_password | urlencode | replace('/', '%2F')`.

MariaDB databases are added with `CREATE DATABASE` and, like PostgreSQL databases, never removed. The role reads the
password from the `[client]` section of `~/.my.cnf` into `mariadb_password`.

Services are systemd user units in `~/.config/systemd/user`. Their `environment` goes into a separate file with mode
`0600`. A missing `workdir` is created. Undeclared units are only removed with `marvin_purge: true`, and only if this
collection created them. A service with `schedule` runs as a oneshot unit, started by a timer with `OnCalendar=` set to
the `schedule` value. Removing `schedule` removes the timer.

A domain with `files` gets its own docroot `/var/www/virtual/<username>/<domain>` instead of the default symlink to
`html`, and the files are copied into it. Other files in the docroot are left alone. `files: []` only creates the
docroot, e.g. for content deployed by rsync.

`web_htpasswd` writes `/var/www/virtual/<username>/.htpasswd` for Basic Auth in `.htaccess`. The hashes are used as
given, e.g. from `htpasswd -nB <name>`. Without users the file is only removed with `marvin_purge: true`, and only if
this collection created it.

`home_files` copies files into the home directory, `dest` relative to `~`, missing directories are created. `mode`
defaults to `0644`. Other files there are left alone, and a file removed from `home_files` stays on the asteroid.

`web_logs` enables the named logs from `uberspace web log list`. Undeclared logs are reported, and only disabled with
`marvin_purge: true`, which also deletes their files.

Mail passwords are only sent when a user is created. Keep them in an encrypted `host_vars/<username>/vault.yml`.

A mail user with `sieve` gets that script as the active Sieve script `main`, uploaded via ManageSieve with
`sieve-connect` on `mail_sieve_server` (default `ansible_host`). This needs the user's `password`. Without `sieve`,
existing scripts are left alone.

## Development

The Nix devShell provides Ansible, ansible-lint and pre-commit. Install the hooks once:

```sh
pre-commit install
```

Run `ansible-test` sanity and unit tests:

```sh
nix run .#test
```

## Contributing

Bug reports and patches are welcome at
<https://codeberg.org/head1328/ansible-collection-uberspace/issues>.

## Funding

Donation links are behind the Sponsor button on Codeberg and GitHub.
If money isn't your thing: a star on
[Codeberg](https://codeberg.org/head1328/ansible-collection-uberspace),
or a quick word to someone whose asteroid could use it, helps just as
much.

## Authors

This project is maintained by the Ansible Uberspace Collection contributors.
See the [AUTHORS](./AUTHORS) file for details.

## License

This project is licensed under the GNU General Public License v3.0 or later.
See the [LICENSE](./LICENSE) file for details.
