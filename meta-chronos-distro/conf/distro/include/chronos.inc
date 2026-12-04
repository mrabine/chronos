require conf/distro/poky.conf

DISTRO = "chronos"
DISTRO_NAME = "chronos"
DISTRO_VERSION = "1.0.0"

# use packaging format ipk
PACKAGE_CLASSES = "package_ipk"

# host tools needed to run testimage
HOSTTOOLS += "ip ping ps scp ssh"

# drop native language support
USE_NLS = "no"

# disable the hash equivalence server
BB_SIGNATURE_HANDLER = "OEBasicHash"
BB_HASHSERVE = ""

# cache
INHERIT += "own-mirrors"
BB_GENERATE_MIRROR_TARBALLS = "1"
SOURCE_MIRROR_URL ?= "https://yocto.joinframework.net/source-mirror/"
SSTATE_MIRRORS ?= "file://.* https://yocto.joinframework.net/sstate-mirror/${MACHINE}/PATH;downloadfilename=PATH"

# users
USERADDEXTENSION = "useradd-staticids"
USERADD_UID_TABLES += "files/static-passwd"
USERADD_GID_TABLES += "files/static-group"

# recipes not used by chronos: conserver's USERADD_PACKAGES resolves empty
# without systemd, which is a fatal useradd error in wrynose
BBMASK += "/recipes-connectivity/conserver/"
BBMASK += "/recipes-connectivity/freeradius/"
