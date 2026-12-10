Name:		xepub
Version:	1.0.8
Release:	1
Summary:	EPUB reader for the Linux desktop
License:        GPL-3+
URL:            https://github.com/xapp-project/xepub
Source0:	https://github.com/xapp-project/xepub/archive/%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch
Group:		Graphical desktop/Other

BuildSystem:    meson

BuildRequires:  gettext
BuildRequires:	gtk-update-icon-cache
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	typelib(Gio)
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  python

Requires:       typelib(Gtk)
Requires:       typelib(WebKit2)
Requires:       python
Requires:       python-gi
Requires:       python-setproctitle
Requires:       python-xapp
Requires:       xapp-symbolic-icons

%description
EPUB reader for the Linux desktop

%prep
%autosetup -p1

%build
%meson_build
 
%install
%meson_install

%find_lang %{name}

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/xepub
%{_datadir}/xepub
%{_datadir}/glib-2.0/schemas/org.x.xepub.gschema.xml
%{_datadir}/applications/org.x.Xepub.desktop
%{_datadir}/icons/hicolor/scalable/apps/xepub.svg
