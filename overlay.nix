final: prev: {
  requireFile = final.callPackage ./src/requirefile/package.nix {
    inherit (prev) requireFile;
  };
  requireFile-ingest = prev.python3Packages.callPackage ./src/ingester/package.nix { };
}
