# Use initng for system initialization
DISTRO_FEATURES:append = " initng"
VIRTUAL-RUNTIME_init_manager ??= "initng"
VIRTUAL-RUNTIME_initscripts ??= ""
VIRTUAL-RUNTIME_login_manager ??= "busybox"
VIRTUAL-RUNTIME_dev_manager ??= "busybox-mdev"
