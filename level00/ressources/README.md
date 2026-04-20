On essaie de trouver comment se connecter a flag00 :

```bash
find / -user flag00 2>/dev/null
```

--> Cela nous donne :
```bash
/rofs/usr/sbin/john
/usr/sbin/john
```
Ces deux fichiers ont ete cree par flag00, ducoup on fait

```bash
cat /usr/sbin/john
```
--> On obtient: 
```bash
cdiiddwpgswtgt
```

En le passant dans https://www.dcode.fr/chiffre-cesar, on obtient : **nottoohardhere**

Donc:

```bash
su flag00
nottoohardhere
getflag
```

--> On obtient le flag disponible dans /level00/flag
