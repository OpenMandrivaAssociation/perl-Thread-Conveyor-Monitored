%define upstream_name Thread-Conveyor-Monitored

Name:		perl-%{upstream_name}
Version:	0.16
Release:	1
Summary:	Monitor values passing through a thread belt
License:	GPL+ or Artistic
Group:		Development/Perl
URL:		https://metacpan.org/dist/Thread-Conveyor-Monitored
Source0:	https://cpan.metacpan.org/authors/id/L/LN/LNATION/%{upstream_name}-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	make
BuildRequires:	perl-devel
BuildRequires:	perl(ExtUtils::MakeMaker)
BuildRequires:	perl(Test::More)
BuildRequires:	perl(load)
BuildRequires:	perl(Thread::Conveyor) >= 0.15
Requires:	perl(Thread::Conveyor) >= 0.15

%description
Thread::Conveyor::Monitored adds a monitoring thread to a Thread::Conveyor
belt. The monitor sees each value placed on the belt and can log it or
react to it.

%prep
%setup -q -n %{upstream_name}-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%make_build

%check
%make_build test

%install
%make_install

%files
%doc README CHANGELOG
%{perl_vendorlib}/Thread
%{_mandir}/man3/*
