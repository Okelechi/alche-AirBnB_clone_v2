#!/usr/bin/python3
"""Fabric script that distributes an archive to the web servers."""
from fabric.api import env, put, run
import os

env.hosts = ["3.9.12.5", "13.135.169.133"]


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
