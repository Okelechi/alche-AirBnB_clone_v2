#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from the web_static folder."""
from datetime import datetime
from fabric.api import local
import os


def do_pack():
    """Create a .tgz archive of web_static in versions/ and return its path."""
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    archive = "versions/web_static_{}.tgz".format(now)
    if not os.path.isdir("versions"):
        if local("mkdir -p versions").failed:
            return None
    print("Packing web_static to {}".format(archive))
    if local("tar -cvzf {} web_static".format(archive)).failed:
        return None
    size = os.stat(archive).st_size
    print("web_static packed: {} -> {}Bytes".format(archive, size))
    return archive
