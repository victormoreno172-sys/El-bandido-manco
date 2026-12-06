# El Bandido Manco

Juego para móvil (horizontal) estilo tragaperras + autobattler en el Lejano Oeste.

- `index.html` + `art/` + `fonts/`: el juego entero (funciona sin internet).
- `app/`: proyecto Android con Capacitor.
- Cada cambio en `main` compila el APK en **Actions** y lo deja en **Releases → El Bandido Manco (Android)** como `BandidoManco.apk`.
- Necesita el secreto `APK_CLAVE` (Settings → Secrets and variables → Actions) para firmar siempre con la misma clave.
