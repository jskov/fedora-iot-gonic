Name: gonic
Version: 0.19.0
Release: 0%{?dist}
Summary: Gonic for mada.dk

License: EUPL-1.2
URL: https://github.com/jskov/fedora-iot-gonic

Source0: %{name}-%{version}.tar.gz

# See https://docs.fedoraproject.org/en-US/packaging-guidelines/Scriptlets/#_systemd
BuildRequires: systemd-rpm-macros

%description

Gonic installation for mada.dk, running in a Systemd container on Fedora IoT.

%global debug_package %{nil}

%prep
%setup -q

%build

image=$(grep '^FROM' Containerfile | cut -d' ' -f 2)
cat gonic.container | sed -e "s,@GONIC_IMAGE@,$image," > %{_builddir}/gonic.container

%install

rm -f %{buildroot}/etc/containers/systemd/users/3030/gonic.container
rm -f %{buildroot}/usr/lib/systemd/system/gonic-prep.service
rm -f %{buildroot}/usr/share/mada/gonic

install -Dp -m644 gonic-prep.service %{buildroot}/usr/lib/systemd/system/gonic-prep.service
install -Dp -m644 %{_builddir}/gonic.container %{buildroot}/etc/containers/systemd/users/3030/gonic.container

%pre

%post
%systemd_post gonic-prep

%preun
%systemd_preun gonic-prep

%postun
%systemd_postun_with_restart gonic-prep

%files

/usr/lib/systemd/system/gonic-prep.service
/etc/containers/systemd/users/3030/gonic.container

%changelog
* Tue Dec 30 2025 Jesper Skov <jskov@mada.dk> 0.19.0-0
- New package built with tito

