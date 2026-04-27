%bcond_with 32bit

Name:           egl-gbm
Version:        1.1.2.1
Release:        1%{?dist}
Summary:        NVIDIA EGL GBM library
Summary(ru):    Библиотека NVIDIA EGL GBM

License:        MIT
URL:            https://github.com/NVIDIA/%{name}
Source0:        https://github.com/NVIDIA/egl-gbm/archive/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      x86_64

BuildRequires:  eglexternalplatform
BuildRequires:  gcc
BuildRequires:  libdrm-devel
BuildRequires:  libglvnd-devel
BuildRequires:  meson
BuildRequires:  pkgconfig
# BuildRequires: mesa-libgbm-devel

Requires:       libdrm
Requires:       libglvnd
Provides:       egl-gbm = %{version}-%{release}
Provides:       pkgconfig(egl-gbm)

%description
The egl-gbm library by NVIDIA provides an implementation of the EGL External Platform interface for GBM (Generic Buffer Management), enabling EGL-based rendering without an X server — for instance in Wayland, DRM/KMS, or headless environments. It allows hardware-accelerated graphics and efficient GPU buffer management in modern embedded and containerized systems.

%description -l ru
Библиотека egl-gbm от NVIDIA предоставляет реализацию интерфейса EGL External Platform для GBM (Generic Buffer Management), позволяя использовать EGL без X-сервера — например, в Wayland, DRM/KMS или headless-окружениях. Она обеспечивает аппаратное ускорение и эффективное управление буферами GPU в современных embedded- и контейнерных системах.

%package        devel
Summary:        Development files for the egl-gbm library
Summary(ru):    Файлы для разработки с библиотекой egl-gbm
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       eglexternalplatform
Requires:       libdrm-devel
Requires:       libglvnd-devel

%description -n %{name}-devel
The egl-gbm-devel subpackage includes header files, pkg-config metadata, and libraries for developing applications using EGL on GBM platforms. It is used for building low-level display servers, compositors, and hardware-accelerated rendering systems.

%description -l ru -n %{name}-devel
Подпакет egl-gbm-devel содержит заголовочные файлы, pkg-config метаданные и библиотеки для разработки приложений, использующих EGL на платформе GBM. Используется при создании низкоуровневых графических систем, композиторов и Wayland-бэкендов с аппаратным ускорением.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
%meson
%meson_build

%if %{with 32bit}
%meson32
%meson32_build
%endif

%install
%meson_install

%if %{with 32bit}
%meson32_install
%endif

%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/libnvidia-egl-gbm.so.1*
%{_libdir}/libnvidia-egl-gbm.so
%{_datadir}/egl/egl_external_platform.d/15_nvidia_gbm.json

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 27 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1.2.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
