# Unicode identifiers

The `unicode_ident` module provides `is_xid_start(code)`, `is_xid_continue(code)`
and `unicode_version()`. Pass a code point as a `u32`. Both predicates return
false for surrogates and values above U+10FFFF. Language-specific rules such as
allowing an initial underscore belong to the caller.

The sorted table stores each position where either Unicode 18.0.0 property
changes. Its low two bits hold the flags. The remaining bits hold the code point.
The [generator and comparison](conformance/compare.py) use the pinned Rust
`unicode-ident` 1.0.27 as the reference. The Makoto library has no Rust runtime
dependency. See the included [Unicode](LICENSE-UNICODE), [MIT](LICENSE-MIT)
and [Apache](LICENSE-APACHE) notices.

From the package directory, cache the locked test dependency once and run the
checks. The comparison checks the generated source and independently enumerates
both predicates across U+0000 through U+10FFFF in a checked native consumer.

```sh
cargo fetch --locked --manifest-path conformance/Cargo.toml
kamotsu test --native
python3 conformance/compare.py --kamotsu "$(command -v kamotsu)"
```

Use `--write` on the comparison to regenerate the table. When changing the
pinned data, review the version function, tests and license notices together.

## Use with Kamotsu

This [Makoto](https://github.com/soramitsu/makoto) source library uses the package name `unicode_ident`. With a matching Kamotsu toolchain on your path, run these commands from a directory for sibling checkouts.

```sh
git clone https://github.com/soramitsu/makoto-unicode-ident.git unicode_ident
kamotsu --package unicode_ident check
kamotsu --package unicode_ident test
```

A sibling application can import the package from its `Kamotsu.toml`.

```toml
[dependencies]
unicode_ident = { path = "../unicode_ident" }
```

## License

[Apache License 2.0](LICENSE). The included Unicode data and upstream materials retain their accompanying notices.
