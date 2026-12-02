SUMMARY = "XPMEM Cross-Partition Memory"
DESCRIPTION = "A Linux kernel module that allows a process to map the memory of another process into its own address space."
LICENSE = "GPL-2.0-only"
LIC_FILES_CHKSUM = "file://../COPYING;md5=b234ee4d69f5fce4486a80fdaf4a4263"

DEPENDS += "autoconf-native automake-native libtool-native"

inherit module

SRC_URI = "git://github.com/hpc/xpmem;branch=master;protocol=https"
SRC_URI += "file://fix-missing-prototypes.patch"
# 8ef21a8: upstream fix for linux 6.9+ (pmd_large/pud_large renamed to pmd_leaf/pud_leaf)
SRCREV = "8ef21a81de33397352c9d8973b0d3102c84c139a"

S = "${UNPACKDIR}/${BP}/kernel"

do_configure() {
    cd ${UNPACKDIR}/${BP}

    if [ ! -f configure ]; then
        ./autogen.sh
    fi

    ./configure \
        --build=${BUILD_SYS} \
        --host=${HOST_SYS} \
        --target=${TARGET_SYS} \
        --prefix=${prefix} \
        --enable-kernel-module \
        --with-kerneldir=${STAGING_KERNEL_DIR} \
        ac_cv_member_struct_task_struct_cpus_mask=yes
}

do_install() {
    install -d ${D}${nonarch_base_libdir}/modules/${KERNEL_VERSION}/kernel/drivers/xpmem
    install -m 0644 ${S}/xpmem.ko ${D}${nonarch_base_libdir}/modules/${KERNEL_VERSION}/kernel/drivers/xpmem/
}

INSANE_SKIP:${PN} += "buildpaths"
INSANE_SKIP:${PN}-src += "buildpaths"
INSANE_SKIP:${PN}-dbg += "buildpaths"

RPROVIDES:${PN} += "kernel-module-${PN}"
