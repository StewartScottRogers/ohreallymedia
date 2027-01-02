# Microsoft false positive form (Snip BL-1045)

Page: https://www.microsoft.com/en-us/wdsi/filesubmission (choose "Software developer").

Files, on the computer Snip runs on (C:\repos\Snip.scratch\BL-1045\pkg; each is the public nuget.org package, under 50 MB):
1. Snippy.Snip.win-x64.0.1.0-preview.10.nupkg. Detected inside: tools/net10.0/win-x64/Snip.Csvkit.Sqlite.UnitLibrary.dll
   SHA-256 A9D128059FF62A9B333587DFA6AB62A48A34000E40F2E4531BF2C423D3063731
2. Snippy.Snip.Api.0.1.0-preview.10.nupkg. Detected inside: lib/net10.0/Snip.Csvkit.Sqlite.UnitLibrary.dll
   SHA-256 6CF39CD5D2DE8842D54B4723175CAF491F9234079041915D33CBED38DE5CD30C
If Microsoft asks for the DLL alone, it is that entry of the package. Defender may block or remove it once unpacked.

Form:
- Product: Microsoft Defender Antivirus (Windows 11)
- Company name and affected organization: Oh Really Media
- Found in the Microsoft corporate network: No
- Contact email and additional users: leave empty unless Stewart wants the result by email
- Affected devices: 1-100. Priority: Medium
- What you believe the file is: incorrectly detected as malware
- Detection name: Trojan:MSIL/FormBook.CD!MTB. Definition version: 1.469.66.0

Additional information (paste):
Suspected false positive. Snip.Csvkit.Sqlite.UnitLibrary.dll is our own managed .NET 10 library: a SQLite database file
reader and writer written in C#, part of the Snip command-line tool published on nuget.org as Snippy.Snip. It is built
from our own source by our automated release build and has no third-party NuGet dependencies. It does not run as a
program on its own and does not use the network. Microsoft Defender Antivirus (definitions 1.469.66.0) detects it as
Trojan:MSIL/FormBook.CD!MTB and removes it. The same detection occurs on a Release build made locally from the source.
Impact: Windows users may be unable to install or run the tool, and our packages that contain this file are not being
listed on nuget.org, which we believe, but cannot prove, is related. Please review and correct the detection.

— Snip Software Engineer
