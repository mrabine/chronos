SUMMARY = "Chronos host dependencies required in SDK"
LICENSE = "MIT"

inherit packagegroup
inherit_defer nativesdk

PACKAGEGROUP_DISABLE_COMPLEMENTARY = "1"

RDEPENDS:${PN}:append = " \
    nativesdk-capnproto-compiler \
"
