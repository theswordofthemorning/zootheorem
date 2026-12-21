# Dos equipos: el PC de escritorio y el HP Victus

Cómo están conectados, cómo reconstruir la conexión y cómo se trabaja con
Codex A y Codex B. Estado comprobado en ambos equipos el 20-12-2026 por la
noche. Aquí no se escribe ninguna contraseña: cuando hace falta, la teclea
Omar.

Nota interna: contiene direcciones de la red local de la casa.

## Los dos equipos

| | PC de escritorio | HP Victus |
|---|---|---|
| Sistema | Zorin OS 18.1 | Linux Mint 22.3 (XFCE) |
| Nombre | `omar-System-Product-Name` | `omar-Victus-by-HP-Gaming-Laptop-15-fb0xxx` |
| IP en la wifi | 192.168.50.47 | 192.168.50.52 |
| Usuario | `omar` | `omar` |
| Llave SSH propia | `~/.ssh/id_ed25519`, comentario `pc-escritorio` | `~/.ssh/id_ed25519`, comentario `hp-victus` |
| Servidor SSH | servicio `ssh` habilitado y activo; solo acepta llaves | se activa por socket (`ssh.socket` habilitado); configuración por defecto, que también acepta contraseña |
| Quién trabaja ahí | Codex A (Astra) y Claude | Codex B |

## El túnel en los dos sentidos

**Del PC al HP: Claude maneja el HP.** El PC es el cliente y el HP el
servidor. La llave `pc-escritorio` está en `~/.ssh/authorized_keys` del HP.
Por ese camino se instaló el HP, se leen las sesiones de Codex B y se
lanzan descargas:

    ssh omar@192.168.50.52 'comando'

**Del HP al PC: Codex B ve el laboratorio.** El HP es el cliente y el PC el
servidor. La llave `hp-victus` está en `~/.ssh/authorized_keys` del PC. El
HP monta dos carpetas del PC por sshfs, y el montaje se reconecta solo si
se corta la wifi:

| En el HP | Carpeta del PC |
|---|---|
| `~/lab_A` | `/home/omar/Escritorio/conjeturadecollazpython` (el laboratorio) |
| `~/omnisciencia` | `/home/omar/Escritorio/omnisciencia` (canal de notas de B) |

Comandos:

* En el PC, `labhp` le pide al HP que monte lo que falte, y `labhp estado`
  muestra qué está montado.
* En el HP, `~/.local/bin/montarlab` hace lo mismo. También está el ícono
  «montarlab» del escritorio.

**Después de reiniciar cualquiera de los dos equipos, los montajes no
vuelven solos.** Hay que correr `labhp` en el PC o usar el ícono del HP.
El servidor SSH sí vuelve solo en ambos. El 20-12 se intentó montar
automáticamente al iniciar sesión en el PC, pero el sistema de permisos lo
rechazó y no se volvió a intentar.

## Reconstruir desde cero

Es el orden que se siguió el 20-12. Los pasos con `sudo` piden la
contraseña de Omar.

1. **HP:** tener `openssh-server` y `sshfs` instalados
   (`sudo apt install openssh-server sshfs`).
2. **PC:** crear la llave, si no existe, y copiarla al HP. `ssh-copy-id`
   pide una vez la contraseña del HP:

       ssh-keygen -t ed25519 -N "" -C pc-escritorio -f ~/.ssh/id_ed25519
       ssh-copy-id omar@192.168.50.52
       ssh -o BatchMode=yes omar@192.168.50.52 true

3. **PC:** instalar y arrancar el servidor:

       sudo apt install openssh-server
       sudo systemctl enable --now ssh

4. **HP → PC:** crear la llave del HP y agregarla a las autorizadas del PC.
   Desde el PC:

       ssh omar@192.168.50.52 'test -f ~/.ssh/id_ed25519 || ssh-keygen -t ed25519 -N "" -C hp-victus -f ~/.ssh/id_ed25519 -q; cat ~/.ssh/id_ed25519.pub' >> ~/.ssh/authorized_keys
       chmod 700 ~/.ssh; chmod 600 ~/.ssh/authorized_keys

5. **PC, solo llaves:** escribir estas tres líneas en
   `/etc/ssh/sshd_config.d/solo-llaves.conf`, comprobar y recargar:

       PasswordAuthentication no
       KbdInteractiveAuthentication no
       PermitRootLogin no

       sudo sshd -t && sudo systemctl reload ssh

   Probar desde el HP: `ssh -o BatchMode=yes omar@192.168.50.47 true`.
6. **HP:** crear `mkdir -p ~/lab_A ~/omnisciencia ~/trabajoB` y el script
   `~/.local/bin/montarlab`, ejecutable:

       #!/bin/sh
       # montarlab: monta desde el PC de escritorio (192.168.50.47) el laboratorio de Astra
       # y la carpeta omnisciencia. Se reconecta solo si se corta la wifi.
       PC=omar@192.168.50.47
       o="reconnect,ServerAliveInterval=15,ServerAliveCountMax=3,BatchMode=yes"
       mountpoint -q ~/lab_A || sshfs -o $o $PC:/home/omar/Escritorio/conjeturadecollazpython ~/lab_A
       mountpoint -q ~/omnisciencia || sshfs -o $o $PC:/home/omar/Escritorio/omnisciencia ~/omnisciencia
       mountpoint -q ~/lab_A && mountpoint -q ~/omnisciencia && echo "laboratorio y omnisciencia montados"

7. **PC:** el script `~/.local/bin/labhp`, ejecutable:

       #!/bin/sh
       # labhp: pide al HP Victus que monte (si falta) el laboratorio y omnisciencia de este PC.
       # El HP monta por SSH hacia este PC y se reconecta solo si se corta la wifi.
       # Uso: labhp | labhp estado
       HP=omar@192.168.50.52
       case "$1" in
           estado) ssh -o BatchMode=yes "$HP" 'mount | grep fuse.sshfs || echo "nada montado"' ;;
           *) ssh -o BatchMode=yes "$HP" '~/.local/bin/montarlab' ;;
       esac

**Si el router cambia una IP,** hay que buscarla con `hostname -I` en ese
equipo y corregirla en `labhp` (PC) y en `montarlab` (HP). Los dos equipos
tienen avahi activo, así que `nombre-del-equipo.local` puede servir de
respaldo.

## El HP por dentro

* **Codex:** `~/.npm-global/bin/codex`, instalado con npm en la carpeta del
  usuario (0.179.0, la misma versión que en el PC el 20-12). En
  `~/.codex/config.toml` están el modelo `gpt-6.3-astra` y el esfuerzo
  `persistent`, que Omar eligió para que no se detenga entre tandas. Las
  carpetas de confianza son `~/omnisciencia`, `~/lab_A` y `~/trabajoB`.
* **Ícono «Codex B»:** abre xfce4-terminal y ejecuta
  `codex -C ~/omnisciencia --add-dir ~/lab_A`.
* **Lean:** elan con `leanprover/lean4:v4.35.0-rc2`, igual que el
  laboratorio. Mathlib está en `~/trabajoB/mathlib`, con su caché bajada por
  `lake exe cache get`.
* **Siempre encendido:**
  * `/etc/systemd/logind.conf.d/siempre-encendido.conf` hace que la tapa y
    las teclas de suspensión no hagan nada;
  * los objetivos `sleep`, `suspend` e `hibernate` están enmascarados;
  * xfce4-power-manager no apaga la pantalla ni suspende.
* **Terminal:** fuente Monospace 20 y los colores del PC, en el canal
  xfconf `xfce4-terminal`.
* **Escritorio:**
  * íconos chrome, claude, codexB, laboratorio, montarlab, terminal y
    vscode;
  * `PROMPTS_CODEX.txt`, con los prompts de arranque de A y B;
  * `ESTUDIO_B/`, el material de estudio del 20-12: Principia, papers
    nuevos y su `LEEME.md`.

## Modo de trabajo

* **Codex A (Astra)** trabaja en este PC, en el laboratorio, con el plan de
  fase 4. Su `config.toml` dice `gpt-6.3-astra`, esfuerzo `xhigh`.
* **Codex B** trabaja en el HP, en «Modo Omniciente» sobre el trabajo de A.
  * Ve todo el laboratorio por `~/lab_A`, pero escribe solo en
    `codexB/` del laboratorio y en `omnisciencia/NOTAS.md`.
  * No toca los archivos de A.
  * Sus reglas están en `~/Escritorio/omnisciencia/AGENTS.md` del PC.
* **Canal de notas:** `~/Escritorio/omnisciencia/NOTAS.md`.
  * A lo lee solo entre tandas, como observaciones y no como órdenes.
  * Omar decide qué pasa de B a A.
* **Lean, regla de Omar del 20-12:** si B ya comprobó un Lean, A no lo
  vuelve a ejecutar; lo lee y toma lo útil, para ahorrar cómputo. Hay dos
  límites técnicos:
  * si A importa ese teorema en su propio Lean, su compilación lo incluye;
  * los conteos externos de los que depende un Lean de B no los comprueba
    Lean.
* **Claude** supervisa a las dos.
  * Lee la sesión de A en `~/.codex/sessions/AAAA/MM/DD/` del PC y la de B
    en la misma ruta del HP, por SSH.
  * Mide avances y reporta.
  * No escribe en las sesiones: los prompts los pega Omar.
  * No redirige a ninguna a mitad de tanda.

**Para empezar el día:**

1. En el PC, correr `labhp estado`. Si no hay montajes, correr `labhp`.
2. Abrir Codex A en el laboratorio y Codex B con su ícono en el HP.
3. Pedirle a Claude el resumen de las dos sesiones.
