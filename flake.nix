{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { nixpkgs, ... }:
    let
      forAll = f: nixpkgs.lib.genAttrs [ "aarch64-darwin" "x86_64-linux" ]
        (system: f nixpkgs.legacyPackages.${system});
    in {
      devShells = forAll (pkgs: {
        default = pkgs.mkShell {
          packages = [ pkgs.ansible pkgs.ansible-lint pkgs.ansible-language-server pkgs.pre-commit ];
        };
      });

      # Mirrors the ansible-test step in .woodpecker/qa.yaml, keep the python version in sync.
      # ansible-core comes from pip: the nixpkgs version lags behind and may not support it yet.
      # PYTHONPATH from the devShell would shadow the venv's ansible-core.
      # ansible-test only runs from an ansible_collections/<namespace>/<name> path.
      apps = forAll (pkgs: {
        test = {
          type = "app";
          program = pkgs.lib.getExe (pkgs.writeShellApplication {
            name = "ansible-test-collection";
            runtimeInputs = [ pkgs.python315 pkgs.git ];
            text = ''
              unset PYTHONPATH
              tmp="$(mktemp -d)"
              trap 'rm -rf "$tmp"' EXIT
              python3 -m venv "$tmp/venv"
              PATH="$tmp/venv/bin:$PATH"
              pip install --quiet ansible-core
              dest="$tmp/ansible_collections/head1328/uberspace"
              mkdir -p "$(dirname "$dest")"
              cp -a "$(git rev-parse --show-toplevel)/." "$dest"
              cd "$dest"
              ansible-test sanity --python ${pkgs.python315.pythonVersion} --requirements
              ansible-test units --python ${pkgs.python315.pythonVersion} --requirements
            '';
          });
        };
      });
    };
}
