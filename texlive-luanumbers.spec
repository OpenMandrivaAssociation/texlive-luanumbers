%global tl_name luanumbers
%global tl_revision 79335

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.5.0
Release:	%{tl_revision}.1
Summary:	Decimal adjustment from a single preamble setup
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/luanumbers
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luanumbers.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luanumbers.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luanumbers.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package automatically rounds eligible decimal literals written
directly in prose and mathematics. Authors do not normally need to wrap
each number in a command or maintain a separate numeric data structure.
Changing one preamble setting can revise the displayed precision
throughout the document.

