Name:           nghttp2
Version:        1.66.0
Release:        2%{?dist}
Summary:        HTTP/2 C library with HPACK
Summary(ru):    Библиотека HTTP/2 на C с поддержкой HPACK
License:        MIT
URL:            https://nghttp2.org
Source0:        https://github.com/nghttp2/nghttp2/releases/download/v%{version}/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig
BuildRequires:  zlib-devel

# RU: Для libnghttp2.pc.
# EN: For libnghttp2.pc.
Provides:       pkgconfig(libnghttp2)

%description
nghttp2 is a C implementation of the HTTP/2 protocol and its header compression algorithm, HPACK. It provides a client/server API for HTTP/2 support in applications and network services.

%description -l ru
nghttp2 — реализация протокола HTTP/2 на языке C и алгоритма сжатия заголовков HPACK. Библиотека предоставляет API для поддержки HTTP/2 в приложениях и сетевых сервисах.

%package devel
Summary:        Development files for nghttp2
Summary(ru):    Файлы разработки для nghttp2
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers and pkg-config file needed to build software against libnghttp2.

%description -l ru -n %{name}-devel
Заголовочные файлы и pkg-config, необходимые для сборки программ с libnghttp2.

%prep
%autosetup -n %{name}-%{version}

%build
%configure \
    --disable-static \
    --enable-lib-only \
    --disable-python-bindings

%make_build

%install
%make_install

find %{buildroot} -type f -name '*.la' -delete
%{_fixperms} %{buildroot}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING*
%doc README* NEWS* AUTHORS*
%{_libdir}/libnghttp2.so.*
%{_docdir}/%{name}/*
%{_mandir}/man1/*

%files -n %{name}-devel
%{_includedir}/nghttp2/
%{_libdir}/libnghttp2.so
%{_libdir}/pkgconfig/libnghttp2.pc


%changelog
* Wed May 27 2026 NiceOS Team <support@niceos.ru> - 1.66.0-2
- EN: Address security issue CVE-2026-27135 for nghttp2.
- RU: Исправление проблемы безопасности CVE-2026-27135 в пакете nghttp2.


* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.66.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
