# Gonic for mada.dk on Fedora IOT

I use this RPM for layering in Fedora IOT.

It runs [gonic](https://github.com/sentriz/gonic) in a [Podman Quadlet](https://docs.podman.io/en/latest/markdown/podman-systemd.unit.5.html) with a preliminary service to fix the integration with the system (user setup).

>[!NOTE]
>This project is Open Source. But I am not interested in providing support or help in any form.
>You are welcome to fork it though!

# Dev notes

## Build RPM

Set up toolbox:

```console
$ distrobox create -i registry.fedoraproject.org/fedora:43 -n fedora-tito --pre-init-hooks "dnf install -y diceware copr-cli copr-rpmbuild rpmbuild selinux-policy-devel tito"
```

Build rpm locally (note that this builds on *committed GIT data only!*):

```console
$ distrobox enter fedora-tito
$ cd ROOT OF REPOSITORY
$ rpmlint gonic.spec
$ rm -rf /tmp/tito/x86_64/ ; tito build --rpm --test
```

Update spec version (--keep-version to keep manually maintained version in spec file):

```console
$ export EDITOR=vi
$ tito tag --keep-version

# This will result in a tag on the git repository, named 'reverse-proxy-$WHATEVER'
# And an updated file .tito/packages/reverse-proxy

# Note that without the above, the build command will fail with the message:
#  ERROR: Unable to lookup latest package info.
#  Perhaps you need to tag first?

$ git push --follow-tags origin
$ rm -rf /tmp/tito/x86_64/ ; tito build --rpm
```


## Installation

### RPM

Install the RPM; the --uninstall allows updating an existing layered rpm (older version):

```console
# Store the RPM locally - do not delete, as long as the RPM is included
$ scp /tmp/tito/x86_64/gonic* mada:/tmp/

$ mv /tmp/gonic-* ~/_local_layers/gonic/
$ sudo rpm-ostree install /var/home/jskov/_local_layers/gonic/gonic-0.19.0-0.git.2.2a9554f.fc43.x86_64.rpm --uninstall gonic
```

Enable the prep-service; the systemd policy for enabling a service does not appear to work (on Atom?):

```console
$ sudo systemctl enable gonic-prep
$ sudo systemctl reboot
```

The user process should be running after restart:

```console
$ sudo systemctl --user -M gonic@ status gonic
XXX
```

See its log output with:

```console
$ journalctl -f -n 1000 | grep gonic
```

### Firewall

(the web console is accessed via the reverse-proxy).

### Data

The package relies on data being provided in:

```
 /opt/data/gonic/music.mada.dk.key            The TLS private key
 /opt/data/gonic/music.mada.dk.fullchain.pem  The TLS certificate chain
 /opt/music/                                  The music to play
```

## Notes

### Debugging

Start the container manually to play with its options like this:

```console
$ sudo su - gonic
[gonic]$ /usr/lib/systemd/user-generators/podman-user-generator --dryrun
(shows the ExecStart command that will be run)
[gonic]$ podman stop gonic
(run the ExecStart command - but remove -d)
[gonic]$ /usr/bin/podman XXX
```

It should be possible to access (locally) with:

```console
$ curl -v --connect-to music.mada.dk:443:10.0.0.10:12443 https://music.mada.dk
```

### Systemd

Tried to use systemd-sysusers but it does not work properly with ostree.

So create users/groups in `gonic-prep` service.

### RPM sources

Built by Tito from last commit,


### TLS

XXX
