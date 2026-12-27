fn main() {
    println!("cargo:rerun-if-changed=kaynaklar");
    #[cfg(windows)]
    {
        let mut kaynak = winresource::WindowsResource::new();
        kaynak
            .set_icon("kaynaklar/pm1.ico")
            .set_manifest_file("kaynaklar/pm1.manifest")
            .set("ProductName", "Pyh0n m1n1")
            .set("FileDescription", "Pyh0n m1n1");
        kaynak.compile().expect("Windows kaynakları derlenemedi");
    }
}
