#
# Conditional build:
%bcond_without	tests	# unit tests
#
%define		pdir	Test
%define		pnam	MockTime-HiRes
Summary:	Test::MockTime::HiRes - replacement of Test::MockTime to work with Time::HiRes
Summary(pl.UTF-8):	Test::MockTime::HiRes - zamiennik Test::MockTime współpracujący z Time::HiRes
Name:		perl-Test-MockTime-HiRes
Version:	0.08
Release:	1
# same as perl
License:	GPL v1+ or Artistic
Group:		Development/Languages/Perl
Source0:	https://www.cpan.org/modules/by-authors/id/T/TA/TARAO/%{pdir}-%{pnam}-%{version}.tar.gz
# Source0-md5:	ba664276b7540ed5f8f76fc68f5f75be
URL:		https://metacpan.org/dist/Test-MockTime-HiRes
BuildRequires:	perl-Module-Build-Tiny
BuildRequires:	perl-devel >= 1:5.8.0
BuildRequires:	rpm-perlprov >= 4.1-13
%if %{with tests}
BuildRequires:	perl-Test-Class
BuildRequires:	perl-Test-MockTime
BuildRequires:	perl-Test-Requires
BuildRequires:	perl-Test-Simple
%endif
Requires:	perl-Test-MockTime
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Test::MockTime::HiRes mocks time() and sleep() so that they work with
Time::HiRes, allowing time-dependent code that uses sub-second
resolution to be tested deterministically.

%description -l pl.UTF-8
Test::MockTime::HiRes podmienia time() i sleep() tak, aby działały z
Time::HiRes, umożliwiając deterministyczne testowanie kodu zależnego
od czasu z rozdzielczością ułamków sekundy.

%prep
%setup -q -n %{pdir}-%{pnam}-%{version}

%build
%{__perl} Build.PL \
	--destdir=$RPM_BUILD_ROOT \
	--installdirs=vendor
./Build

%{?with_tests:./Build test}

%install
rm -rf $RPM_BUILD_ROOT

./Build install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc Changes README.md
%dir %{perl_vendorlib}/Test/MockTime
%{perl_vendorlib}/Test/MockTime/HiRes.pm
%{_mandir}/man3/Test::MockTime::HiRes.3pm*
