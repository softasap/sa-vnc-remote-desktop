sa-vnc-remote-desktop
=====================

Installs x11vnc server guardened by {{vnc_password}}

x11vnc attaches to an EXISTING X display — pair it with a desktop/X session
(the role wires the display from `vnc_display_no` and `vnc_xauthority`; on a
real desktop box `vnc_user` is the logged-in user). The molecule test
scaffolding stands up a headless Xvfb display to verify the full VNC round
trip; that test harness is not part of the role itself.

Example of use:
```YAML

     - {
         role: "sa-vnc-remote-desktop"
       }

```

Advanced:
```YAML
     - {
         role: "sa-vnc-remote-desktop",
         vnc_password: "myverysecurevncpasswordyeah",
         vnc_params: "-auth /root/.Xauthority -forever -loop -noxdamage -repeat -rfbauth /etc/x11vnc.pass -rfbport 5900 -shared -display :12 -xkb -bg -ncache 10 -ncache_cr"
       }
```

See box-example for standalone installation example

Remarks

1. Default vnc_password value is: 'vnc'.

   SECURITY: the default password is kept only for backward compatibility so
   legacy playbooks keep converging — it is NOT safe for real use. Always
   override it:

   ```YAML
   - role: "sa-vnc-remote-desktop"
     vars:
       vnc_password: "myverysecurevncpasswordyeah"
   ```

   The role stores the password with `x11vnc -storepasswd` (run with
   `no_log`, so the password never appears in ansible run logs) into the
   rfbauth file /etc/x11vnc.pass, locked to mode 0600.

Supported platforms
-------------------

Ubuntu (jammy, noble), Debian (bookworm, trixie), EL9 via EPEL9, Alpine
(systemd on deb/EL platforms, OpenRC unit on Alpine). The x11vnc package is
distro-tracked (no upstream pin): observed spread across platforms
0.9.16.x–0.9.17. The legacy upstart unit is dropped (no supported platform
runs upstart; systemd + OpenRC cover the matrix).

Molecule tests
--------------

Default scenario (libvirt, 4 platforms: ubuntu2404, debian13, rocky9,
alpine319): converge stands up an Xvfb display on :0, the role installs and
wires x11vnc against it, and the verifier performs a real RFB protocol
handshake on port 5900 (TCP connect + "RFB 003.00x" banner read), checks
service liveness/enablement/process args, and proves restart survival by
re-observing the banner after a service restart.

Docker scenario (ubuntu2404 + ubuntu2604): package + config-level checks
(service restart and the .Xauthority wiring are skipped in containers by the
`docker_test` convention; the live RFB protocol proof lives in the libvirt
scenario).

```bash
make molecule-libvirt        # full libvirt matrix
make molecule-docker         # CI suite
poetry run molecule converge -s default   # iterate without teardown
```

Usage with ansible galaxy workflow
----------------------------------

2. If you installed the sa-vnc-remote-desktop rule using the command


`
   ansible galaxy install softasap.sa-vnc-remote-desktop
`

the role will be available in the folder library\softasap.sa-vnc-remote-desktop.
Please adjust the path accordingly.
```YAML

     - {
         role: "softasap.sa-vnc-remote-desktop",
         vnc_password: "myverysecurevncpasswordyeah"
       }

```


Copyright and license
---------------------

Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)
