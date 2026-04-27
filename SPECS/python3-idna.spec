Name:           python3-idna
Version:        3.7
Release:        1%{?dist}
Summary:        Library to support internationalized domain names in applications
Summary(ru):    Библиотека для работы с международными доменными именами в приложениях

License:        BSD-3-Clause
URL:            https://pypi.python.org/pypi/idna
Source0:        https://files.pythonhosted.org/packages/source/i/idna/idna-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3
BuildRequires:  python3-devel
BuildRequires:  python3-libs
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml

Requires:       python3
Requires:       python3-libs

%description
idna is a Python library that implements the IDNA (Internationalized Domain
Names in Applications) standards, providing support for processing and
converting domain names containing non-ASCII characters according to IDNA2008.

%description -l ru
idna — библиотека Python, реализующая стандарт IDNA (Internationalized Domain
Names in Applications) и обеспечивающая обработку и преобразование доменных
имен, содержащих не-ASCII символы, в соответствии с IDNA2008.

%prep
%autosetup -n idna-%{version}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist idna
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%check
pytest

%files
%defattr(-,root,root,-)
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.7-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
