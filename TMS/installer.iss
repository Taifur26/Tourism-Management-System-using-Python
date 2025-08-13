; Tourism Management System Installer Script

[Setup]
AppName=Tourism Management System
AppVersion=1.0
DefaultDirName={pf}\Tourism Management System
DefaultGroupName=Tourism Management System
OutputDir=installer
OutputBaseFilename=TourismManagementSystem-Setup
Compression=lzma
SolidCompression=yes
PrivilegesRequired=admin
ChangesAssociations=yes
UninstallDisplayIcon={app}\TMS.exe

; Create a desktop icon
[Icons]
Name: "{group}\Tourism Management System"; Filename: "{app}\TMS.exe"; WorkingDir: "{app}"; IconFilename: "{app}\TMS.exe"
Name: "{commondesktop}\Tourism Management System"; Filename: "{app}\TMS.exe"; WorkingDir: "{app}"; IconFilename: "{app}\TMS.exe"

; Files to install
[Files]
Source: "dist\TMS.exe"; DestDir: "{app}"; Flags: ignoreversion

; Create a data directory for JSON files
[Dirs]
Name: "{app}\data"

; Registry entries
[Registry]
; File association for JSON files
Root: HKCR; Subkey: ".tourism"; ValueType: string; ValueData: "TourismManagementSystem"; Flags: uninsdeletevalue
Root: HKCR; Subkey: "TourismManagementSystem"; ValueType: string; ValueData: "Tourism Management System File"; Flags: uninsdeletekey
Root: HKCR; Subkey: "TourismManagementSystem\DefaultIcon"; ValueType: string; ValueData: "{app}\TMS.exe,0"; Flags: uninsdeletekey
Root: HKCR; Subkey: "TourismManagementSystem\shell\open\command"; ValueType: string; ValueData: """{app}\TMS.exe"" ""%1"""; Flags: uninsdeletekey

; Run the program after installation
[Run]
Filename: "{app}\TMS.exe"; Description: "Launch Tourism Management System"; Flags: nowait postinstall skipifsilent

; Uninstall entries
[UninstallDelete]
Type: filesandordirs; Name: "{app}\data"

; Code for checking if application is running
[Code]
function InitializeSetup(): Boolean;
var
  ResultCode: Integer;
begin
  // Check if the application is running
  if Exec(ExpandConstant('{app}\TMS.exe'), '', '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then begin
    if ResultCode = 0 then begin
      // Application is not running, continue with installation
      Result := True;
    end else begin
      // Application is running, show message and abort
      MsgBox('Tourism Management System is currently running. Please close it before continuing with the installation.', mbError, MB_OK);
      Result := False;
    end;
  end else begin
    // Application doesn't exist, continue with installation
    Result := True;
  end;
end;