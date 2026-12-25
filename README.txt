LoadingCreate - kreator falszywych ekranow ladowania

URUCHOMIENIE: zainstaluj Pythona (python.org), potem: py LoadingCreate.py
INSTALATOR .EXE (NSIS): zainstaluj NSIS (nsis.sourceforge.io), potem uruchom Zbuduj_Instalator.bat -> LoadingCreate_Setup.exe
SAM PROGRAM: Zbuduj_EXE.bat -> dist\LoadingCreate\LoadingCreate.exe

JEZYKI ekranow i instalatora: Polski, English, Deutsch, Francais, Espanol, Italiano, Ukrainska.
STYLE: kreatora (Ustawienia > Wyglad: Inno Setup, NSIS, Windows 11, Ciemny, Windows 98, macOS); okien aplikacji (Inno Setup, NSIS, Windows Installer, Nowoczesny, Przegladarka, Prosty); niebieskiego ekranu (4 style).
SZCZEGOLY (przycisk na stronie opcji): kolory, czcionka, rozmiary, logo, ikona aplikacji, lista plikow z .dll i assets (wlasna lub losowa).
ZAAWANSOWANE: jezyk, klawisz wyjscia, opoznienie, restarty, poczatkowy postep, petla, blokada Alt+F4, sygnal dzwiekowy.

Teksty instalatora: about_*.txt i license_*.txt (UTF-16, edytuj w Notatniku i zapisz jako Unicode). Nazwe wydawcy zmienisz w LoadingCreate.nsi (PUBLISHER).
Esc (lub wybrany klawisz) zamyka kazdy gotowy ekran.
