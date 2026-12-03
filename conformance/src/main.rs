//! Generate the transitions of the two Unicode identifier properties from the pinned Rust crate.

fn main() {
    assert_eq!(unicode_ident::UNICODE_VERSION, (18, 0, 0));
    let mut previous = 0;
    for code in 0..=0x10ffff {
        let flags = char::from_u32(code).map_or(0, |c| {
            u32::from(unicode_ident::is_xid_start(c))
                | (u32::from(unicode_ident::is_xid_continue(c)) << 1)
        });
        if flags != previous {
            println!("{code} {flags}");
            previous = flags;
        }
    }
}
