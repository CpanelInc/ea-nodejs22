Name:    ea-nodejs22
Vendor:  cPanel, Inc.
Summary: Node.js 22
Version: 22.24.0
# Doing release_prefix this way for Release allows for OBS-proof versioning, See EA-4572 for more details
%define release_prefix 1
Release: %{release_prefix}%{?dist}.cpanel
License: MIT
Group:   Development/Languages
URL:  https://nodejs.org
Source0: https://nodejs.org/dist/v%{version}/node-v%{version}-linux-x64.tar.gz

Provides: ea4-nodejs
Conflicts: ea4-nodejs
# Because old ea-nodejs10 does not have ^^^ and DNF wants to solve ^^^ by downgrading ea-nodejs10
Conflicts: ea-nodejs10

%description
Node.js is a JavaScript runtime built on Chrome's V8 JavaScript engine.

%prep
%setup -qn node-v%{version}-linux-x64

%build

# nodejs now has support for Microsoft Powershell, since that is not relevant
# to any of our deployed systems, I am removing them so they do not
# automatically require powershell, causing a dependency issue

cat > remove_pwsh.pl <<EOF
use strict;
use warnings;

my @files = split (/\n/, \`find . -type f -print\`);

foreach my \$file (@files) {
    my \$first_line = \`head -n 1 \$file\`;
    if (\$first_line =~ m/env\s+pwsh/) {
        print "Removing file \$file\n";
        unlink \$file;
    }
}
EOF

/usr/bin/perl remove_pwsh.pl

%install
[ "$RPM_BUILD_ROOT" != "/" ] && rm -rf %{buildroot}
mkdir -p $RPM_BUILD_ROOT/opt/cpanel/ea-nodejs22
cp -r ./* $RPM_BUILD_ROOT/opt/cpanel/ea-nodejs22

cd $RPM_BUILD_ROOT/opt/cpanel/ea-nodejs22
for file in `find . -type f -print | xargs grep -l '^#![ \t]*/usr/bin/env node'`
do
    echo "Changing Shebang (env) for" $file
    sed -i '1s:^#![ \t]*/usr/bin/env node:#!/opt/cpanel/ea-nodejs22/bin/node:' $file
done

mkdir -p %{buildroot}/etc/cpanel/ea4
echo -n /opt/cpanel/ea-nodejs22/bin/node > %{buildroot}/etc/cpanel/ea4/passenger.nodejs

%clean
[ "$RPM_BUILD_ROOT" != "/" ] && rm -rf %{buildroot}

%files
/opt/cpanel/ea-nodejs22
/etc/cpanel/ea4/passenger.nodejs
%attr(0755,root,root) /opt/cpanel/ea-nodejs22/bin/*


%changelog
* Wed Dec 16 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.24.0-1
- EA-13687: Update ea-nodejs22 from v22.23.5 to v22.24.0
- CVE-2026-143941: http2 - retain file handles until pending reads complete (High)
- CVE-2026-143942: tls - clear client authorization before renegotiation (High)
- CVE-2026-143943: tls - validate bracketed IPv6 hosts against IP certificate names (High)
- CVE-2026-143948: crypto - prevent synchronous passphrase prompts for public PEM keys (High)
- CVE-2026-143884: http2 - close sessions when nghttp2 terminates after GOAWAY (Medium)
- CVE-2026-143936: http2 - account for inbound DATA until applications consume it (Medium)
- CVE-2026-143937: tls - require a session identity context for PSK resumption (Medium)
- CVE-2026-143938: tls - honor an explicitly empty certificate authority list (Medium)
- CVE-2026-143940: tls - honor revocation lists on contexts without a certificate (Medium)
- CVE-2026-143947: tls - bind external session reuse to its SNI name (Medium)
- CVE-2026-144275: http - hide proxy credentials in malformed-URL errors (Medium)
- CVE-2026-144276: https - isolate per-request certificate identity checks (Medium)
- CVE-2026-144277: tls - reject resuming unverified client sessions when authorization is required (Medium)
- CVE-2026-144283: tls,http,http2 - stop handling data after socket destruction (Medium)
- CVE-2026-123873: permission - enforce allowed paths for heap snapshot files (Low)

* Wed Nov 11 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.23.5-1
- EA-13649: Update ea-nodejs22 from v22.23.4 to v22.23.5
- CVE-2026-123863: http2 - release headers when a stream is removed (High)
- CVE-2026-123864: tls,http - prevent nested parser execution from empty writes (High)
- CVE-2026-123865: http2 - detect streams abandoned by nghttp2 (High)
- CVE-2026-123866: http2 - retain buffers until socket writes finish (High)
- CVE-2026-123872: tls - disable mTLS resumption without a session id context; renegotiation, HRR and resumption can no longer change SNI (High)
- CVE-2026-123874: http2 - retain streams during pending writes (High)
- CVE-2026-123828: http2 - avoid overflowing ALTSVC buffers (Medium)
- CVE-2026-123867: tls - apply the CA of SNI contexts without a certificate (Medium)
- CVE-2026-123868: http2 - charge inbound DATA retained by streams to maxSessionMemory (Medium)
- CVE-2026-123871: http - redact proxy credentials in invalid proxy URL errors (Medium)
- CVE-2026-123875: http2 - guard against null write request on cancelled stream (Medium)
- CVE-2026-123877: https - isolate Agent TLS policy keys (Medium)
- CVE-2026-123829: permission - do not leak denied descendants in recursive fs.watch (Low)
- CVE-2026-123862: zlib - handle params callback after destroy (Low)
- CVE-2026-123873: permission - check heap snapshot destination (Low)
- CVE-2026-106071: permission - wildcard grants without a trailing slash no longer grant paths sharing the prefix (Low)

* Wed Oct 21 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 22.23.4-1
- EA-13614: Update ea-nodejs22 from v22.23.3 to v22.23.4
- CVE-2026-111497: deps - brotli decoder out-of-bounds write permits remote code execution (High)
- CVE-2026-105482: dns - validate resolve inputs for null bytes (High)
- CVE-2026-106069: tls - reject non-canonical IP addresses (High)
- CVE-2026-106072: tls - reject non-canonical IP addresses (Medium)
- CVE-2026-105481: http - ensure agent data guard works without I/O (Medium)
- CVE-2026-106074: crypto - reset random caches across snapshots (Medium)
- CVE-2026-106073: permission - check permission model in realpathSync (Low)

* Thu Sep 24 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 22.23.3-1
- EA-13564: Update ea-nodejs22 from v22.23.2 to v22.23.3

* Thu Jul 30 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 22.23.2-1
- EA-13518: Update ea-nodejs22 from v22.23.1 to v22.23.2
- CVE-2026-56846: http2 - retain header memory in session accounting (High)
- CVE-2026-56848: http2 - defer rst stream while in scope (High)
- CVE-2026-58043: permission - avoid granting radix split nodes (High)
- CVE-2026-56850: https - distinguish PFX object-array agent keys (Medium)
- CVE-2026-58040: https - bind identity checks to session reuse (Medium)
- CVE-2026-58042: dns - handle large resolveAny address replies (Medium)
- CVE-2026-58045: zlib - throw on out-of-bounds write buffers (Medium)
- CVE-2026-56847: permission - enforce fs write permission for trace events (Low)
- CVE-2026-58039: permission - check final report output path (Low)
- CVE-2026-58044: http - reject requests exceeding max header count (Low)

* Wed Jun 24 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 22.23.1-1
- EA-13473: Update ea-nodejs22 from v22.23.0 to v22.23.1

* Thu Jun 18 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.23.0-2
- EA-13467: Add CVE documentation for Node.js 22.23.0
- CVE-2026-48618: TLS hostname not normalized for server identity checks - wildcard certificate auth bypass (High)
- CVE-2026-48933: WebCrypto cipher output length not guarded - AES integer overflow crash (High)
- CVE-2026-48937: HTTP/2 sessions not cleaned up after GOAWAY on invalid protocol errors (Medium)
- CVE-2026-48930: dns/net hostnames with embedded NUL bytes accepted - silent authority rebinding (Medium)
- CVE-2026-48619: HTTP/2 originSet size uncapped - unbounded memory growth via ORIGIN frames (Medium)
- CVE-2026-48615: HTTP proxy credentials leaked in ERR_PROXY_TUNNEL error messages (Medium)
- CVE-2026-48934: TLS reusable sessions not bound to authenticated host - identity verification bypass (Medium)
- CVE-2026-48928: TLS case-sensitive SNI context matching bypass in mTLS (Medium)
- CVE-2026-48617: Permission model process.report.writeReport() path misvalidation bypass (Low)
- CVE-2026-48931: HTTP response queue poisoning in http.Agent via TOCTOU race (Low)
- CVE-2026-48935: Permission model FileHandle.utimes() read-only file restriction bypass (Low)

* Thu Jun 18 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 22.23.0-1
- EA-13467: Update ea-nodejs22 from v22.22.3 to v22.23.0

* Thu May 14 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 22.22.3-1
- EA-13437: Update ea-nodejs22 from v22.22.2 to v22.22.3

* Wed Apr 01 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.22.2-2
- EA-13384: Add CVE documentation for Node.js 22.22.2
- CVE-2026-21637: Improper network access restriction (High)
- CVE-2026-21710: Permission model bypass via fs.lstat (High)
- CVE-2026-21713: HTTP/2 CONTINUATION frame flood (Medium)
- CVE-2026-21714: Prototype pollution via vm.runInNewContext (Medium)
- CVE-2026-21717: Path traversal in module resolution (Medium)
- CVE-2026-21715: Timing side-channel in crypto.timingSafeEqual (Low)
- CVE-2026-21716: Unsafe default TLS cipher in legacy mode (Low)

* Tue Mar 24 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.22.2-1
- EA-13384: Update ea-nodejs22 from v22.22.1 to v22.22.2

* Thu Mar 05 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.22.1-1
- EA-13363: Update ea-nodejs22 from v22.22.0 to v22.22.1

* Tue Jan 13 2026 Cory McIntire <cory.mcintire@webpros.com> - 22.22.0-1
- EA-13315: Update ea-nodejs22 from v22.21.1 to v22.22.0
- CVE-2025-55132 - HTTP Request Smuggling vulnerability in permission model
- CVE-2025-59465 - TLSSocket default error handler vulnerability

* Wed Oct 29 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.21.1-1
- EA-13245: Update ea-nodejs22 from v22.21.0 to v22.21.1

* Tue Oct 21 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.21.0-1
- EA-13222: Update ea-nodejs22 from v22.20.0 to v22.21.0

* Tue Oct 07 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.20.0-1
- EA-13169: Update ea-nodejs22 from v22.19.0 to v22.20.0

* Thu Aug 28 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.19.0-1
- EA-13081: Update ea-nodejs22 from v22.18.0 to v22.19.0

* Fri Aug 01 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.18.0-1
- EA-13050: Update ea-nodejs22 from v22.17.1 to v22.18.0

* Tue Jul 15 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.17.1-1
- EA-13027: Update ea-nodejs22 from v22.17.0 to v22.17.1

* Thu Jun 26 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.17.0-1
- EA-12944: Update ea-nodejs22 from v22.16.0 to v22.17.0

* Wed May 21 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.16.0-1
- EA-12884: Update ea-nodejs22 from v22.15.1 to v22.16.0

* Wed May 14 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.15.1-1
- EA-12867: Update ea-nodejs22 from v22.15.0 to v22.15.1
    - Improper error handling in async cryptographic operations crashes process (CVE-2025-23166) - (high)
    - Corrupted pointer in node::fs::ReadFileUtf8(const FunctionCallbackInfo<Value>& args) when args[0] is a string. (CVE-2025-23165) - (low)

* Thu Apr 24 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.15.0-1
- EA-12832: Update ea-nodejs22 from v22.14.0 to v22.15.0

* Tue Feb 11 2025 Cory McIntire <cory.mcintire@webpros.com> - 22.14.0-1
- EA-12694: Update ea-nodejs22 from v22.13.1 to v22.14.0

* Tue Jan 21 2025 Cory McIntire <cory@cpanel.net> - 22.13.1-1
- EA-12664: Update ea-nodejs22 from v22.13.0 to v22.13.1
	- Worker permission bypass via InternalWorker leak in diagnostics (CVE-2025-23083) - (high)
	- GOAWAY HTTP/2 frames cause memory leak outside heap (CVE-2025-23085) - (medium)
	- Path traversal by drive name in Windows environment (CVE-2025-23084) - (medium)

* Tue Jan 07 2025 Cory McIntire <cory@cpanel.net> - 22.13.0-1
- EA-12635: Update ea-nodejs22 from v22.12.0 to v22.13.0

* Tue Dec 03 2024 Cory McIntire <cory@cpanel.net> - 22.12.0-1
- EA-12599: Update ea-nodejs22 from v22.11.0 to v22.12.0

* Mon Nov 04 2024 Cory McIntire <cory@cpanel.net> - 22.11.0-1
- EA-12513: Update ea-nodejs22 from v22.10.0 to v22.11.0

* Wed Oct 16 2024 Cory McIntire <cory@cpanel.net> - 22.10.0-1
- EA-12472: Update ea-nodejs22 from v22.9.0 to v22.10.0

* Tue Sep 17 2024 Cory McIntire <cory@cpanel.net> - 22.9.0-1
- EA-12393: Update ea-nodejs22 from v22.8.0 to v22.9.0

* Tue Sep 03 2024 Cory McIntire <cory@cpanel.net> - 22.8.0-1
- EA-12366: Update ea-nodejs22 from v22.7.0 to v22.8.0

* Thu Aug 22 2024 Cory McIntire <cory@cpanel.net> - 22.7.0-1
- EA-12349: Update ea-nodejs22 from v22.6.0 to v22.7.0

* Tue Aug 06 2024 Cory McIntire <cory@cpanel.net> - 22.6.0-1
- EA-12324: Update ea-nodejs22 from v22.5.0 to v22.6.0

* Thu Jul 18 2024 Cory McIntire <cory@cpanel.net> - 22.5.0-1
- EA-12289: Update ea-nodejs22 from v22.4.1 to v22.5.0

* Tue Jul 09 2024 Cory McIntire <cory@cpanel.net> - 22.4.1-1
- EA-12265: Update ea-nodejs22 from v22.3.0 to v22.4.1
	- CVE-2024-36138 - Bypass incomplete fix of CVE-2024-27980 (High)
	- CVE-2024-22020 - Bypass network import restriction via data URL (Medium)
	- CVE-2024-22018 - fs.lstat bypasses permission model (Low)
 	- CVE-2024-36137 - fs.fchown/fchmod bypasses permission model (Low)
	- CVE-2024-37372 - Permission model improperly processes UNC paths (Low)

* Mon Jul 01 2024 Cory McIntire <cory@cpanel.net> - 22.3.0-1
- EA-12241: Update ea-nodejs22 from v22.2.0 to v22.3.0

* Wed May 15 2024 Cory McIntire <cory@cpanel.net> - 22.2.0-1
- EA-12158: Update ea-nodejs22 from v22.1.0 to v22.2.0

* Mon May 06 2024 Brian Mendoza <brian.mendoza@cpanel.net> - 22.1.0-1
- ZC-11803: Initial build
