{
    description = "Python template";
    inputs = {
            nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
    };
    outputs = {self, nixpkgs,...}:
    let
        system = "x86_64-linux";
        pkgs = nixpkgs.legacyPackages.${system};
    in
    {
        devShells.${system}.default = pkgs.mkShell {
            packages = with pkgs; [
                python311
                uv
                pyright
                sqlite
            ];
        };
    };
}
