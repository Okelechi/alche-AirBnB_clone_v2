#!/usr/bin/python3
"""Fabric script that deletes out-of-date archives locally and remotely."""
from fabric.api import cd, env, lcd, local, run
import os

env.hosts = ["3.9.12.5", "13.135.169.133"]


def do_clean(number=0):
    """Delete all archives except the `number` most recent ones."""
    number = int(number)
    keep = 1 if number < 2 else number

    archives = sorted(os.listdir("versions"))
    with lcd("versions"):
        for archive in archives[:-keep]:
            local("rm -f ./{}".format(archive))

    with cd("/data/web_static/releases"):
        releases = run("ls -tr").split()
        releases = [r for r in releases if "web_static_" in r]
        for release in releases[:-keep]:
            run("rm -rf ./{}".format(release))
