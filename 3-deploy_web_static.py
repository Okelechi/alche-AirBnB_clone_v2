#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to the web servers."""
from datetime import datetime
from fabric.api import env, local, put, run
import os

env.hosts = ["<IP web-01>", "<IP web-02>"]
archive_path = None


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


def do_deploy(archive_path):
    """Upload an archive to the web servers and make it the current release."""
    if not os.path.isfile(archive_path):
        return False
    file_name = os.path.basename(archive_path)
    name = file_name.split(".")[0]
    release = "/data/web_static/releases/{}/".format(name)
    commands = [
        "mkdir -p {}".format(release),
        "tar -xzf /tmp/{} -C {}".format(file_name, release),
        "rm /tmp/{}".format(file_name),
        "mv {0}web_static/* {0}".format(release),
        "rm -rf {}web_static".format(release),
        "rm -rf /data/web_static/current",
        "ln -s {} /data/web_static/current".format(release),
    ]
    if put(archive_path, "/tmp/{}".format(file_name)).failed:
        return False
    for command in commands:
        if run(command).failed:
            return False
    print("New version deployed!")
    return True


def deploy():
    """Pack web_static once and deploy the new archive to the web servers."""
    global archive_path
    if archive_path is None:
        archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
